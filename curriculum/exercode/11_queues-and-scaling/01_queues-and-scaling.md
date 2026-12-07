---
name: Queues, retries, and scaling
availableLanguageIds:
  - python
---

# Queues, retries, and scaling

A queue separates producer and consumer. At-least-once delivery can produce duplicates. An idempotent operation is safe to repeat with the same identity.

```python
processed = set()
message_id = "m-1"
if message_id not in processed:
    processed.add(message_id)
    print("apply side effect")
else:
    print("skip duplicate")
```

```yaml question
id: queue_idempotency
type: select
question: Why should a worker protect its side effect with an idempotency key?
options:
  - 'A message may be delivered more than once'
  - 'A queue always delivers exactly once'
  - 'It removes the need for tests'
  - 'It changes a network route'
answerIndex: 0
hint: Consider acknowledgement failure after a successful side effect.
explanation: A worker can repeat a message when acknowledgement fails, so the side effect must be safe to repeat.
```

Process one message, fail before acknowledgement, deliver it again, and add duplicate protection. Then test success, retry, malformed message, and exhausted retry cases. Define visibility timeout, dead-letter behavior, alerting, and the scaling signal.
