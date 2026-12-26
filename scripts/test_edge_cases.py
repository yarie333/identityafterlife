from pathlib import Path
import sys
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from engine.ingestion import load_data, enrich_identities
from engine.detection import (
    detect_r1,
    detect_r2,
    detect_r3,
    detect_r5,
    detect_r6,
    detect_r8,
)
from engine.validation import validate_data

AS_OF = "2026-12-17"
DATA_DIR = BASE_DIR / "data" / "synthetic" / "clinic"

ACCOUNT = "user001@clinic.example"
ORPHAN = "orphan@clinic.example"
CONTRACTOR = "user060@clinic.example"


def fresh_data():
    return enrich_identities(load_data(DATA_DIR))


def detected(findings, upn):
    return upn in findings["upn"].values


def test_future_departure():
    data = fresh_data()

    data.loc[
        data["upn"].eq(ACCOUNT),
        "termination_date"
    ] = pd.Timestamp("2027-01-01")

    assert not detected(detect_r1(data, AS_OF), ACCOUNT)


def test_future_signin():
    data = fresh_data()

    data.loc[
        data["upn"].eq(ACCOUNT),
        "last_sign_in"
    ] = pd.Timestamp("2027-01-01")

    assert not detected(detect_r2(data, AS_OF), ACCOUNT)


def test_disabled_account_signin():
    data = fresh_data()

    data.loc[
        data["upn"].eq(ACCOUNT),
        "enabled"
    ] = False

    assert detected(detect_r2(data, AS_OF), ACCOUNT)


def test_service_account():
    data = fresh_data()

    data.loc[
        data["upn"].eq(ORPHAN),
        "is_service_account"
    ] = True

    assert not detected(detect_r5(data, AS_OF), ORPHAN)


def test_unknown_mfa():
    data = fresh_data()

    data.loc[
        data["upn"].eq(ACCOUNT),
        "mfa_registered"
    ] = pd.NA

    assert not detected(detect_r6(data, AS_OF), ACCOUNT)


def test_inactivity_boundary():
    data = fresh_data()

    mask = data["upn"].eq(CONTRACTOR)

    data.loc[mask, "last_sign_in"] = (
        pd.Timestamp(AS_OF) - pd.Timedelta(days=90)
    )

    assert detected(detect_r8(data, AS_OF), CONTRACTOR)

    data.loc[mask, "last_sign_in"] = (
        pd.Timestamp(AS_OF) - pd.Timedelta(days=89)
    )

    assert not detected(detect_r8(data, AS_OF), CONTRACTOR)


def test_multiple_roles():
    data = load_data(DATA_DIR)

    extra_role = pd.DataFrame([{
        "upn": ACCOUNT,
        "group_or_role": "Security Administrator",
        "is_privileged": "yes",
    }])

    data["access"] = pd.concat(
        [data["access"], extra_role],
        ignore_index=True,
    )

    enriched = enrich_identities(data)

    assert len(enriched) == 61

    account = enriched.loc[
        enriched["upn"].eq(ACCOUNT)
    ].iloc[0]

    assert account["role_count"] == 2

    findings = detect_r3(enriched, AS_OF)

    assert findings["upn"].eq(ACCOUNT).sum() == 1


def test_invalid_data():
    data = load_data(DATA_DIR)

    data["accounts"].loc[0, "last_sign_in"] = "2027-01-01"
    data["accounts"].loc[1, "mfa_registered"] = "unknown"
    data["accounts"].loc[2, "password_last_set"] = "invalid-date"

    warnings = validate_data(data, AS_OF)

    assert len(warnings) == 3

    assert set(warnings["field"]) == {
        "last_sign_in",
        "mfa_registered",
        "password_last_set",
    }


if __name__ == "__main__":

    tests = [
        test_future_departure,
        test_future_signin,
        test_disabled_account_signin,
        test_service_account,
        test_unknown_mfa,
        test_inactivity_boundary,
        test_multiple_roles,
        test_invalid_data,
    ]

    passed = 0

    print("\nIDENTITYAFTERLIFE EDGE-CASE TESTS")
    print("=" * 55)

    for test in tests:

        try:
            test()
            print(f"PASS: {test.__name__}")
            passed += 1

        except Exception as error:
            print(f"FAIL: {test.__name__}: {error!r}")

    print("=" * 55)
    print(f"Tests passed: {passed}/{len(tests)}")

    sys.exit(0 if passed == len(tests) else 1)