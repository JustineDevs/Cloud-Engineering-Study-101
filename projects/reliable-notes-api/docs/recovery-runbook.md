# Recovery runbook

Use this runbook for a safe failure drill. Do not run destructive steps against a real AWS account without a backup, a cost limit, and explicit cleanup evidence.

## 1. Detect

- What did the user experience?
- Which health check, log, metric, or test changed?
- When did the problem begin?

## 2. Contain

- Stop sending new traffic if needed.
- Record the last known good version.
- Avoid deleting data while the cause is still uncertain.

## 3. Diagnose

Check one boundary at a time:

1. request and input;
2. application process;
3. network and port;
4. identity and permissions;
5. storage and data;
6. delivery or deployment.

## 4. Recover

State the exact repair, run the health check, run the relevant tests, and verify that data is present.

## 5. Learn

Record the timeline, user impact, cause, contributing factor, repair, prevention, and one improvement to the runbook or test suite. Keep the review blameless.

## Evidence record

Environment: local / Floci / AWS  
Region:  
Service/resource:  
RTO target:  
RPO target:  
Observed RTO:  
Observed RPO:  
Cleanup completed: yes / no  
Remaining limitation:
