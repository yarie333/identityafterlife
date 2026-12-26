from pathlib import Path
import sys
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(BASE_DIR))

from engine.ingestion import load_data, enrich_identities
from engine.detection import run_detection


DATA_DIR = BASE_DIR / "data" / "synthetic"

REFERENCE_DATE = "2026-12-17"

ORGANIZATIONS = [
    "nonprofit",
    "tutoring",
    "clinic",
]

KEY_COLUMNS = [
    "organization",
    "rule_id",
    "upn",
]


def evaluate_detection():

    answer_key = pd.read_csv(
        DATA_DIR / "answer_key.csv"
    )

    all_findings = []

    for organization in ORGANIZATIONS:

        data = load_data(
            DATA_DIR / organization
        )

        enriched = enrich_identities(data)

        findings = run_detection(
            enriched,
            REFERENCE_DATE,
        )

        findings["organization"] = organization

        all_findings.append(findings)

    actual = pd.concat(
        all_findings,
        ignore_index=True,
    )

    # Ensure each finding is unique
    assert not actual.duplicated(
        KEY_COLUMNS
    ).any(), "Duplicate detection findings"

    assert not answer_key.duplicated(
        KEY_COLUMNS
    ).any(), "Duplicate answer-key entries"

    expected_set = set(
        answer_key[KEY_COLUMNS].itertuples(
            index=False,
            name=None,
        )
    )

    actual_set = set(
        actual[KEY_COLUMNS].itertuples(
            index=False,
            name=None,
        )
    )

    true_positives = actual_set & expected_set

    false_positives = actual_set - expected_set

    false_negatives = expected_set - actual_set

    tp = len(true_positives)
    fp = len(false_positives)
    fn = len(false_negatives)

    precision = (
        tp / (tp + fp) * 100
        if tp + fp else 0
    )

    recall = (
        tp / (tp + fn) * 100
        if tp + fn else 0
    )

    results = []

    for organization in ORGANIZATIONS:

        expected = {
            item for item in expected_set
            if item[0] == organization
        }

        detected = {
            item for item in actual_set
            if item[0] == organization
        }

        results.append({
            "Organization": organization,
            "Expected": len(expected),
            "Detected": len(detected),
            "TP": len(expected & detected),
            "FP": len(detected - expected),
            "FN": len(expected - detected),
            "Status": (
                "PASS"
                if expected == detected
                else "FAIL"
            ),
        })

    print("\nIDENTITYAFTERLIFE DETECTION TEST")
    print("=" * 65)

    print(
        pd.DataFrame(results).to_string(
            index=False
        )
    )

    print("\nOVERALL RESULTS")
    print("=" * 65)

    print(f"Expected findings: {len(expected_set)}")
    print(f"Detected findings: {len(actual_set)}")
    print(f"True positives:    {tp}")
    print(f"False positives:   {fp}")
    print(f"False negatives:   {fn}")
    print(f"Precision:         {precision:.2f}%")
    print(f"Recall:            {recall:.2f}%")

    if false_positives:
        print("\nUnexpected findings:")

        for finding in sorted(false_positives):
            print(finding)

    if false_negatives:
        print("\nMissed findings:")

        for finding in sorted(false_negatives):
            print(finding)

    passed = (
        expected_set == actual_set
        and len(expected_set) > 0
    )

    print(
        "\nBENCHMARK:",
        "PASSED" if passed else "FAILED"
    )

    return passed


if __name__ == "__main__":

    sys.exit(
        0 if evaluate_detection() else 1
    )