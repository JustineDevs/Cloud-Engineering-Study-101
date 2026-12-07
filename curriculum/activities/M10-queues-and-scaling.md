# Module 10: Queues, retries, and scaling

**Objective:** Build an idempotent worker and reason about duplicate delivery, retries, and capacity.

| Stage | Activity | Evidence | Adaptive route |
|---|---|---|---|
| Diagnose | Explain producer, queue, consumer, visibility timeout, retry, dead-letter queue, and idempotency. | Concept map | Below 60%: simulate one message by hand. Above 85%: add poison messages and backpressure. |
| Scaffold | Process a small local queue, fail one message, retry it, and record the result. | Message timeline | Stuck: use one worker and one message. Ready early: run two workers and compare duplicate behavior. |
| Practice | Implement the async note-processing worker with duplicate-message protection and tests. | Worker, tests, duplicate-delivery output | Failed test: identify whether the duplicate was prevented, detected, or safely repeated. |
| Transfer | Choose retry and dead-letter policies for the Notes API. | Operations decision record | Extension: estimate capacity and scaling signals. |

**Tutor questions:** What happens if the worker succeeds but the acknowledgement fails? Which operation must be safe to repeat?

## Detailed execution guide

### Activity 1 — Diagnose: reason about delivery guarantees (25 minutes)

Draw producer, queue, consumer, acknowledgement, retry, visibility timeout, dead-letter queue, and side effect. Walk through success, worker crash, acknowledgement failure, and poison-message paths.

**Verification:** State which operation must be idempotent and why at-least-once delivery can produce duplicates.

### Activity 2 — Scaffold: process one message safely (45 minutes)

1. Create one message with a stable id.
2. Process it successfully and record the side effect.
3. Simulate a failure before acknowledgement.
4. Deliver it again and observe the duplicate.
5. Add a processed-id check or idempotent write and repeat.

**Adaptive route:** If the invariant is unclear, reduce to one message and one side effect. If correct, add two workers.

### Activity 3 — Practice: build the worker and duplicate test (75 minutes)

Implement the async note-processing worker with bounded retries, an explicit failure result, duplicate protection, and a dead-letter outcome. Test success, retry, duplicate, malformed message, and exhausted retry cases.

**Pass condition:** Repeating the same message does not create an unsafe duplicate side effect, and exhausted messages are visible for inspection.

**Extension:** Measure throughput and estimate the scaling signal.

### Activity 4 — Transfer: choose queue operations policy (30 minutes)

Write the retry count, visibility timeout, dead-letter condition, idempotency key, alert, and operator action. Explain how a higher traffic volume changes cost and capacity.

**Adaptive decision:** Unsafe duplicate repeats Activity 2. Passing duplicate tests advances to M11. A ready learner models a poison-message storm.
