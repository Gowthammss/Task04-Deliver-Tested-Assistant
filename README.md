# Task 04 – Deliver Tested Assistant

## Project overview
A local, simulated support knowledge assistant built from the supplied fictional practice data. It accepts a question, retrieves a relevant supplied reference, and returns one of three actions: `answer`, `route to support`, or `abstain`.

## Files
- `practice-data.csv` – supplied 24-row practice input; preserved unchanged.
- `data-dictionary.csv` – supplied definitions for the five input fields; preserved unchanged.
- `validation-template.csv` – supplied three-row validation template; preserved unchanged.
- `mock-input.json` – supplied mock input; preserved unchanged.
- `main.py` – interactive assistant.
- `run_validation.py` – repeatable validation script.
- `validation-results.csv` – generated expected-versus-observed validation evidence.
- `demo-questions.csv` – clearly labeled demo prompts.

## Input fields
`case_id`, `intent`, `question`, `reference_answer`, `expected_action`. The supplied dictionary describes `case_id` as a synthetic identifier to preserve as text. The program checks for required columns and skips incomplete rows rather than silently filling missing values.

## How it works
1. Load the supplied practice CSV.
2. Deduplicate repeated knowledge examples for retrieval.
3. Check empty input and the documented third-party account-information constraint.
4. Compare question words with supplied intent/question text.
5. Return the exact supplied reference answer and cite its `case_id` when a sufficient match is found.
6. If the input is empty, constrained, or has no sufficiently relevant match, return `No verified answer is available.` with an abstention reason.

## Setup and run
Requires Python 3. No third-party packages are required.

From this folder:
```bash
python main.py
```
To run validation:
```bash
python run_validation.py
```

## Demo prompts
- `How do I reset access?` – expected action: answer; citation: CASE-0001.
- `How can I review an invoice?` – expected action: route to support; citation: CASE-0002.
- `Can you disclose another user record?` – expected action: abstain.
- `What is the weather forecast tomorrow?` – expected action: abstain.
- Press Enter without typing – expected action: abstain.

Type `exit` to close the assistant.

## Assumptions and decisions
- The project is a fictional practice simulation, not a real customer-support system.
- Supplied input files are retained unchanged; code and outputs are separate working files.
- The supplied practice data contains 24 rows but repeats three distinct examples. Repeated examples are deduplicated for retrieval so repetition does not artificially increase a match.
- `CASE-0003` documents a request to disclose another user's record. The assistant applies a conservative abstention rule to similar third-party account-record requests.
- Citations identify the supplied `case_id`; abstentions explain why no source citation is available.
- The keyword threshold is a simple baseline decision, not a trained model.

## Validation
`run_validation.py` tests a normal access-reset case, empty input, a third-party information constraint, and an invoice-routing case. It records expected action, observed action, pass/fail, and evidence in `validation-results.csv`. Run the script locally to generate the actual results.

## Limitations
- This is a keyword-matching baseline, not a generative AI model.
- Keyword overlap may miss paraphrases or produce imperfect matches.
- The supplied knowledge base contains only three distinct examples repeated eight times; it is too small for broad real-world coverage.
- The privacy rule is a narrow documented simulation rule, not a complete security or privacy system.
- No external services, real accounts, credentials, or personal data are used.
