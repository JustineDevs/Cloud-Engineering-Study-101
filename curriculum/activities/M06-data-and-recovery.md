# Module 06: Data and recovery

**Objective:** Select storage based on access patterns and prove backup and restore behavior.

| Stage | Activity | Evidence | Adaptive route |
|---|---|---|---|
| Diagnose | Compare in-memory, object, key-value, and relational storage for Notes API operations. | Decision matrix | Below 60%: classify by access pattern. Above 85%: include consistency, recovery, and cost. |
| Scaffold | Add persistence locally, create a backup, delete test data, and restore it. | Before/after records and commands | Stuck: use a three-record fixture. Ready early: corrupt one record and define recovery behavior. |
| Practice | Implement the selected storage slice and automated backup/restore verification. | Code, backup artifact, passing verifier | Failed restore: distinguish backup existence from restore correctness. |
| Transfer | Defend DynamoDB versus RDS for this workload. | Architecture decision record | Extension: add retention and recovery-point objectives. |

**Tutor questions:** What is the access pattern? What can be lost? How do you prove the restored data is correct?

## Detailed execution guide

### Activity 1 — Diagnose: choose storage from access patterns (25 minutes)

List create, read-by-ID, list, update, delete, backup, and restore operations. For each, record expected scale, consistency, query shape, recovery need, and cost sensitivity. Compare in-memory, object, key-value, and relational approaches.

**Verification:** Your decision matrix names a primary choice, rejected alternatives, and the constraint that drove the decision.

### Activity 2 — Scaffold: backup and restore a fixture (45 minutes)

1. Create three known notes with stable IDs.
2. Export or snapshot them using the local storage method.
3. Delete one record and corrupt another in a controlled copy.
4. Restore into a clean location.
5. Compare restored records with the original fixture and record differences.

**Expected observation:** A backup existing is not proof that restore works. Correctness requires comparing expected and restored data.

### Activity 3 — Practice: persistence plus automated recovery (70 minutes)

Implement the selected storage slice, a backup command, and a restore command. Add tests for empty data, duplicate IDs, missing records, corrupted input, and repeat restore. Capture commands and outputs.

**Pass condition:** A clean run can create data, back it up, destroy the working copy, restore it, and verify equality.

**Extension:** Define recovery point and recovery time objectives and test against them locally.

### Activity 4 — Transfer: write the storage ADR (25 minutes)

Write the decision, context, alternatives, consistency model, backup design, recovery limits, cost assumptions, and future trigger for reconsideration. Present it as if requesting review.

**Adaptive decision:** Restore failure repeats Activity 2. Correct restore plus defensible ADR advances to M07. A ready learner models a scale or query change.
