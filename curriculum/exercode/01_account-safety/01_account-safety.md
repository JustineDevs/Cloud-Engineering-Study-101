---
name: Account safety and Console orientation
availableLanguageIds:
  - python
---

# Account safety and Console orientation

Before creating a cloud resource, identify the account, active Region, identity, resource, and action. A **read-only action** inspects state. A **state-changing action** creates, updates, or deletes something. A **billable action** may create usage charges.

Write a six-row safety table before opening a lab. For each row include the meaning, an example, the risk, and evidence that would prove cleanup.

```python
checks = {
    "identity": "who is acting",
    "region": "where the resource is located",
    "resource": "what object can change",
    "action": "what operation is requested",
}
for name, meaning in checks.items():
    print(f"{name}: {meaning}")
```

Run the example and explain why `identity` and `region` must be recorded before a lab.

```yaml question
id: account_read_only
type: select
question: Which action is read-only?
options:
  - 'Listing the status of an existing resource'
  - 'Creating a new resource'
  - 'Changing a security rule'
  - 'Deleting a resource'
answerIndex: 0
hint: Read-only actions inspect state without changing it.
explanation: Listing status is an inspection; the other actions change account state.
```

Use the Console orientation activity to record identity, Region, timestamp, service, observation, permission state, and cleanup evidence. Prefer Floci or a local emulator. If you use AWS, tag the resource, record the expected cost, and delete it before leaving the session.

```yaml question
id: account_cleanup
type: text
question: What evidence proves that a temporary resource was cleaned up?
answerPattern: '.*(resource.*absent|deleted|no longer exists).*'
modelAnswer: The resource is absent from the resource list after deletion.
hint: A delete command alone is not proof.
explanation: Cleanup needs an observed post-delete state, not only an attempted action.
```
