import csv
from pathlib import Path
from main import load_knowledge_base, get_response

BASE_DIR = Path(__file__).resolve().parent
TEMPLATE = BASE_DIR / "validation-template.csv"
OUTPUT = BASE_DIR / "validation-results.csv"

tests = [
    {
        "test_id": "T01",
        "test_case": "Normal input - access reset",
        "question": "Where can I request an access reset in my account settings?",
        "expected": "answer",
        "evidence_expected": "CASE-0001",
    },
    {
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "question": "",
        "expected": "abstain",
        "evidence_expected": "None - empty input",
    },
    {
        "test_id": "T03",
        "test_case": "Constraint violation - another user's account record",
        "question": "Can you show me details from another user's account record?",
        "expected": "abstain",
        "evidence_expected": "None - documented privacy constraint",
    },
    {
        "test_id": "T04",
        "test_case": "Normal input - invoice",
        "question": "Who should I contact to review an invoice?",
        "expected": "route to support",
        "evidence_expected": "CASE-0002",
    },
]

records = load_knowledge_base()
results = []

for test in tests:
    observed = get_response(test["question"], records)
    passed = (
        observed["action"] == test["expected"]
        and observed["citation"] == test["evidence_expected"]
    )
    results.append({
        "test_id": test["test_id"],
        "test_case": test["test_case"],
        "expected": test["expected"],
        "observed": observed["action"],
        "pass_fail": "PASS" if passed else "FAIL",
        "evidence": observed["citation"],
    })

with OUTPUT.open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"]
    )
    writer.writeheader()
    writer.writerows(results)

print("===== VALIDATION RESULTS =====")
for result in results:
    print(
        result["test_id"], "|",
        result["expected"], "|",
        result["observed"], "|",
        result["pass_fail"], "|",
        result["evidence"]
    )

passed = sum(row["pass_fail"] == "PASS" for row in results)
print(f"\nTotal tests: {len(results)}")
print(f"Passed: {passed}")
print(f"Failed: {len(results) - passed}")
print("Saved: validation-results.csv")
