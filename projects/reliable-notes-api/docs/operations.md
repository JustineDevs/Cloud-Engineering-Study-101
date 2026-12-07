# Operations evidence

Use this file during M07, M10, M12, and M13. Replace the blanks with observations from your own run.

## Service targets

| Indicator | Target | How to measure | Result |
|---|---|---|---|
| Health response | Under 500 ms | `curl` or a small timing script | |
| Error rate | Under 1% during normal checks | `/metrics` and request count | |
| Availability | 99% during the exercise | Health checks over the test window | |
| Recovery time (RTO) | 15 minutes or less | Incident timeline | |
| Data-loss window (RPO) | 5 minutes or less | Backup/restore observation | |

An indicator is a measurement. A target is the result you want. A target without a measurement is only a hope.

## Load exercise

1. Record the starting version and database size.
2. Send a small, safe request workload.
3. Record request count, latency, errors, and CPU or process observations.
4. Identify the first bottleneck.
5. Change one thing and repeat the same workload.
6. Record whether the result improved, stayed the same, or became worse.

Environment: local / Floci / AWS  
Date:  
Workload:  
Before result:  
Change:  
After result:  
Conclusion:

## Incident record

Incident:  
User impact:  
Detection signal:  
Start time:  
Recovery time:  
Likely cause:  
Repair:  
Prevention:
