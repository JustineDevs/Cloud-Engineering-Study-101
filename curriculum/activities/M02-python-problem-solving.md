# Module 02: Python and atomic problem solving

**Objective:** Implement small transformations with Python primitives and verify them with edge cases.

| Stage | Activity | Evidence | Adaptive route |
|---|---|---|---|
| Diagnose | Solve one list, dictionary, set, exception, and JSON question without a reference. | Five attempts and confidence ratings | Below 60%: work one input/output example at a time. Above 85%: state complexity before coding. |
| Scaffold | Extend a worked status-code counter by changing the input format and malformed-input policy. | Modified function and three tests | Stuck: use the input/output shape hint. Ready early: add a bounded-memory constraint. |
| Practice | Implement the in-memory Notes API and five isolated challenges with terminal verification. | API, tests, challenge files, passing verifier | Failed test: reduce to the smallest failing input, then repair. |
| Transfer | Explain where the local dictionary, validation, and exception paths map to a service design. | Mapping note and tested commit | Extension: add idempotent update behavior. |

**Tutor questions:** What is the invariant? Which input is invalid? What does the test prove that a manual example does not?

## Detailed execution guide

### Activity 1 — Diagnose: make the data shape explicit (25 minutes)

**Scenario:** The Notes API receives JSON, validates it, stores it, and returns JSON. Before writing code, you must make the transformation visible.

1. Write one valid note, one missing-field note, one wrong-type note, and one empty collection.
2. For each, state input, output, error behavior, and invariant.
3. Solve one counting problem with a dictionary and one membership problem with a set.
4. State time and space complexity in plain language.

**Expected result:** You can explain why a list, dictionary, set, tuple, and exception are chosen rather than using them by habit.

**Scaffold:** Prompt: state the transformation. Concept hint: key lookup or membership. Shape hint: `input -> validation -> state change -> output`. Micro-example: count three status codes. The smaller model can produce questions, not the completed solution.

**Verification:** Keep all first attempts, even incorrect ones. Score 4/5 retrieval answers before independent practice.

### Activity 2 — Scaffold: mutate a worked algorithm (40 minutes)

Start from a tiny status-code counter and change exactly one constraint at a time: malformed lines are ignored, ties are deterministic, and input length is bounded.

1. Write three examples and one counterexample.
2. Implement the smallest loop using `dict.get`.
3. Add validation and deterministic sorting.
4. Run tests after each change and record the first failing input.
5. Explain the invariant: after each input, the dictionary contains the count for every valid status seen so far.

**Expected observation:** The algorithm remains visible; a library call does not hide the counting model.

**Adaptive route:** Failed tests trigger a smaller input and a shape hint. A passing edge-case suite triggers a memory or complexity extension.

### Activity 3 — Practice: build the in-memory Notes API (60 minutes)

Implement create, read, update, and delete operations using Python primitives.

**Constraints:** IDs are stable, missing IDs return a defined error, invalid payloads do not mutate state, and operations are covered by automated tests.

1. Define the function contracts.
2. Implement validation before mutation.
3. Add happy-path, boundary, and invalid-input tests.
4. Run `python` or the project verifier from a clean shell.
5. Review the diff and remove unverified generated code.

**Pass condition:** Invalid input leaves state unchanged and the verifier catches a regression if that guarantee is removed.

**Extension:** Add an idempotent update operation and test repeating it.

### Activity 4 — Transfer: map primitives to service behavior (25 minutes)

Create a table mapping dictionary lookup, validation, exceptions, JSON, and tests to a future DynamoDB/RDS-backed implementation. State which guarantees remain in application code and which move to storage.

**Adaptive decision:** If the invariant cannot be stated, repeat Activity 2. If tests pass and the explanation is clear, advance to M03. If ready early, write a malicious or malformed input test.
