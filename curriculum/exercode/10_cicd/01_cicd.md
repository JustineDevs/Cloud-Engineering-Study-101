---
name: CI/CD and release safety
availableLanguageIds:
  - python
---

# CI/CD and release safety

A delivery pipeline moves a change through tests, packaging, artifact identity, deployment, health verification, and rollback. A green unit-test job is not proof that a deployed service is healthy.

```python
steps = ["test", "package", "deploy", "health_check"]
print(" -> ".join(steps))
```

```yaml question
id: cicd_rollback
type: select
question: What does rollback require?
options:
  - 'A known-good artifact and a defined recovery trigger'
  - 'Deleting the source repository'
  - 'Ignoring the health check'
  - 'Changing several releases at once'
answerIndex: 0
hint: Recovery needs a target and a condition.
explanation: Rollback is reproducible when the last known good artifact and trigger are explicit.
```

Run checks from a clean checkout. Build a pipeline that packages, deploys to a safe target, performs a smoke test, and records the last known good version. Inject a failed release, stop promotion, and roll back. Write the release checklist.
