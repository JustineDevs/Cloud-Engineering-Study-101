# Module 07: Observability and incidents

**Objective:** Detect, diagnose, recover from, and document a seeded service failure.

**Project evidence:** Use [`projects/reliable-notes-api/docs/operations.md`](../../projects/reliable-notes-api/docs/operations.md) to define one SLO, observe `/metrics`, and record an incident timeline.

| Stage | Activity | Evidence | Adaptive route |
|---|---|---|---|
| Diagnose | Distinguish logs, metrics, traces, symptoms, causes, and user impact. | Incident vocabulary check | Below 60%: classify provided examples. Above 85%: connect one symptom to multiple hypotheses. |
| Scaffold | Add structured logs and a health metric, then watch a normal request and a failed request. | Sample logs, metric definition, observation | Stuck: log one event with request ID and status. Ready early: add latency percentiles. |
| Practice | Inject a failure, use the runbook, restore service, and verify the recovery. | Runbook, timeline, alarm/check output | If diagnosis takes too long: repeat with one known failure and narrower scope. |
| Transfer | Define a small SLO and explain what action an alarm should trigger. | SLO, alert rule, postmortem | Extension: distinguish detection from prevention. |

**Tutor questions:** What did the user experience? Which signal changed first? What action is safe while the cause is uncertain?

## Detailed execution guide

### Activity 1 — Diagnose: classify signals and impact (25 minutes)

Given sample events, classify each as log, metric, trace, symptom, cause, or user impact. Connect one user complaint to at least two possible causes. Write what evidence would distinguish them.

**Verification:** Explain why a log line alone is not an SLO and why a green process does not prove a healthy service.

### Activity 2 — Scaffold: instrument one request (45 minutes)

1. Add a request ID, timestamp, route, status, and duration to a structured log.
2. Add one counter and one latency observation.
3. Run a healthy request and a known failure.
4. Compare signals and identify the first changed observation.
5. Define a small SLO with numerator, denominator, and time window.

**Model route:** Smaller model helps classify signals. Larger model reviews alert noise and operational consequences.

### Activity 3 — Practice: incident drill (75 minutes)

Seed one failure: wrong port, unavailable storage, denied permission, or failing health check. Use the runbook to detect, triage, mitigate, verify recovery, and communicate status. Record a timeline with exact evidence.

**Pass condition:** You restore service without guessing silently and can state user impact, cause, repair, and prevention.

**Extension:** Add an alarm threshold and test false-positive behavior.

### Activity 4 — Transfer: write the postmortem (30 minutes)

Write a blameless postmortem with summary, impact, timeline, root cause, contributing factors, detection, recovery, corrective actions, and one action that improves observability rather than only fixing code.

**Adaptive decision:** If symptom and cause are conflated, replay the known failure. A complete recovery record advances to M08. A ready learner critiques alert fatigue.
