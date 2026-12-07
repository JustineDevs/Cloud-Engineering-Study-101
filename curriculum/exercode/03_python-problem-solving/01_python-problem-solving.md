---
name: Python primitives and atomic verification
availableLanguageIds:
  - python
---

# Python primitives and atomic verification

An atomic problem has one transformation, explicit input constraints, an output contract, and a terminal check. A dictionary stores key/value associations. A set stores unique membership. An invariant is a fact that remains true during a loop.

```python
statuses = [200, 404, 200, 500]
counts = {}
for status in statuses:
    counts[status] = counts.get(status, 0) + 1
print(counts)
```

The invariant is that `counts[status]` equals the number of valid occurrences seen so far.

```yaml question
id: python_dictionary
type: select
question: What is the main purpose of the dictionary in the example?
options:
  - 'To count occurrences by status code'
  - 'To preserve only the last item'
  - 'To sort all values automatically'
  - 'To open a network port'
answerIndex: 0
hint: The keys are status codes and the values are counts.
explanation: Each dictionary value records the number of times its key has appeared.
```

Implement the in-memory Notes API with validation before mutation. Add happy-path, boundary, and invalid-input tests. Run the project verifier after each change. The scoped checkpoint is [Count status codes](../problems/count-status-codes).

```yaml question
id: python_invalid_state
type: select
question: What should invalid input do before changing stored notes?
options:
  - 'Return a defined error and leave state unchanged'
  - 'Insert a partial record'
  - 'Ignore the error and continue'
  - 'Delete all existing records'
answerIndex: 0
hint: Validation must happen before mutation.
explanation: Rejecting invalid input without mutation preserves the API invariant.
```
