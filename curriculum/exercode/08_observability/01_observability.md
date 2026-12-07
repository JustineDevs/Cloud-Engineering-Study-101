---
name: Observability and incidents
availableLanguageIds:
  - python
---

# Observability and incidents

A log records an event. A metric records a measured value over time. A trace follows work across boundaries. An SLO is a target for user-visible behavior.

```python
event = {"route": "/health", "status": 200, "duration_ms": 4}
print(event["route"], event["status"], event["duration_ms"])
```

```yaml question
id: observability_signal
type: select
question: Which signal is best for measuring request latency over time?
options:
  - 'A metric'
  - 'A single source-code comment'
  - 'A Git branch name'
  - 'A cleanup checklist'
answerIndex: 0
hint: Look for a measured value that can be aggregated over time.
explanation: Metrics support aggregation and alerting for latency behavior.
```

Add request ID, route, status, and duration to structured logs. Run a healthy request and a known failure. Seed a failure, use the runbook to detect, triage, mitigate, verify recovery, and write a timeline. Finish with a blameless postmortem.
