from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "synthetic"

expected = {
    "nonprofit": (25, 5, 25, 0),
    "tutoring": (40, 10, 41, 11),
    "clinic": (60, 15, 61, 48)
}

answer_key = pd.read_csv(DATA_DIR / "answer_key.csv")

print("IDENTITYAFTERLIFE - DATA VALIDATION")
print("=" * 45)

for org, counts in expected.items():

    roster = pd.read_csv(DATA_DIR / org / "roster.csv")
    terminations = pd.read_csv(
        DATA_DIR / org / "terminations.csv"
    )
    accounts = pd.read_csv(DATA_DIR / org / "accounts.csv")
    access = pd.read_csv(DATA_DIR / org / "access.csv")

    findings = answer_key[
        answer_key["organization"] == org
    ]

    print(f"\nOrganization: {org.upper()}")
    print(f"People: {len(roster)}")
    print(f"Departures: {len(terminations)}")
    print(f"Accounts: {len(accounts)}")
    print(f"Access records: {len(access)}")
    print(f"Expected findings: {len(findings)}")

    assert len(roster) == counts[0]
    assert len(terminations) == counts[1]
    assert len(accounts) == counts[2]
    assert len(findings) == counts[3]

    assert roster["person_id"].is_unique
    assert accounts["upn"].is_unique
    assert access["upn"].isin(accounts["upn"]).all()

    print("Validation: PASSED")

assert len(answer_key) == 59
assert set(answer_key["rule_id"]) == {
    f"R{i}" for i in range(1, 9)
}
assert not answer_key.duplicated(
    ["organization", "rule_id", "upn"]
).any()

print("\nFINDINGS BY RULE")
print(answer_key["rule_id"].value_counts().sort_index())

print("\nAll dataset validation checks passed.")