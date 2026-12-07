---
name: Capstone and communication
availableLanguageIds:
  - python
---

# Capstone and communication

The capstone is a clean-checkout evidence run for the Reliable Notes API. It must build, test, operate, fail safely, recover, and explain its choices.

```python
evidence = ["build", "tests", "request-path", "failure-recovery", "cleanup"]
missing = [item for item in evidence if item == ""]
print("evidence items:", len(evidence), "missing:", len(missing))
```

```yaml question
id: capstone_evidence
type: select
question: What should happen when a final claim has no verification evidence?
options:
  - 'Return to the owning module and produce the missing evidence'
  - 'Mark the claim complete anyway'
  - 'Hide the limitation'
  - 'Replace the test with confidence'
answerIndex: 0
hint: A confidence rating is not an artifact.
explanation: The capstone routes missing evidence back to the module responsible for producing it.
```

Rehearse clean build, request flow, identity path, failure drill, and cleanup. Then perform the complete evidence run from a clean checkout. Present architecture, request, identity, storage, observability, delivery, recovery, security, cost, and one decision you would revisit at ten times the traffic.
