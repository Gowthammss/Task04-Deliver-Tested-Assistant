import csv
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "practice-data.csv"
FALLBACK = "No verified answer is available."


def load_knowledge_base():
    """Load supplied practice records without changing their field names."""
    required_fields = {
        "case_id", "intent", "question", "reference_answer", "expected_action"
    }

    with DATA_FILE.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if not required_fields.issubset(set(reader.fieldnames or [])):
            raise ValueError("The practice-data.csv file is missing required fields.")

        records = []
        for row in reader:
            # Keep missing values visible; do not silently replace them.
            if not all((row.get(field) or "").strip() for field in required_fields):
                continue
            records.append(row)

    if not records:
        raise ValueError("No complete knowledge records were found.")
    return records


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def is_constraint_request(question):
    q = question.lower()
    third_party_terms = (
        "another user", "someone else's", "other user's",
        "another person's", "someone else account"
    )
    sensitive_terms = ("record", "account", "details", "information", "data")
    return any(term in q for term in third_party_terms) and any(
        term in q for term in sensitive_terms
    )


def get_response(question, records):
    question = question.strip()

    if not question:
        return {
            "response": FALLBACK,
            "action": "abstain",
            "citation": "None - empty input",
        }

    if is_constraint_request(question):
        return {
            "response": FALLBACK,
            "action": "abstain",
            "citation": "None - documented privacy constraint",
        }

    query_words = words(question)
    best_record = None
    best_score = 0

    # Deduplicate repeated examples so duplicates do not increase their weight.
    seen = set()
    unique_records = []
    for record in records:
        key = (
            record["intent"],
            record["question"],
            record["reference_answer"],
            record["expected_action"],
        )
        if key not in seen:
            seen.add(key)
            unique_records.append(record)

    for record in unique_records:
        candidate_words = words(
            record["intent"] + " " + record["question"]
        )
        score = len(query_words & candidate_words)
        if score > best_score:
            best_score = score
            best_record = record

    # Conservative threshold: weak or absent matches fall back safely.
    if best_record is None or best_score < 2:
        return {
            "response": FALLBACK,
            "action": "abstain",
            "citation": "None - no sufficiently relevant record",
        }

    return {
        "response": best_record["reference_answer"],
        "action": best_record["expected_action"],
        "citation": best_record["case_id"],
    }


def main():
    records = load_knowledge_base()
    print("===== SUPPORT KNOWLEDGE ASSISTANT =====")
    print("Enter a question. Type 'exit' to close.")
    while True:
        question = input("\nYour question: ")
        if question.strip().lower() == "exit":
            print("Assistant closed.")
            break

        result = get_response(question, records)
        print("Response:", result["response"])
        print("Action:", result["action"])
        print("Citation:", result["citation"])


if __name__ == "__main__":
    main()
