---
name: Data and recovery
availableLanguageIds:
  - python
---

# Data and recovery

Choose storage from access patterns, consistency, recovery, and cost. A backup is not proven until it can be restored and compared with expected data.

```python
expected = {"id": "n-1", "text": "learn"}
restored = {"id": "n-1", "text": "learn"}
print(expected == restored)
```

```yaml question
id: data_restore
type: select
question: What proves that a backup is usable?
options:
  - 'A restore produces the expected records and passes verification'
  - 'A backup file exists'
  - 'A backup command returned quickly'
  - 'The database was never tested'
answerIndex: 0
hint: Recovery must be observed, not assumed.
explanation: Restore correctness is shown by comparing restored data with an expected fixture.
```

Create three stable notes, back them up, delete or corrupt a working copy, restore it, and compare records. Implement automated checks for empty data, duplicates, missing records, corrupted input, and repeat restore. Write a storage decision record comparing DynamoDB and RDS for this workload.
