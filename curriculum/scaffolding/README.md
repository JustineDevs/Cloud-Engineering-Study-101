# Getting the right amount of help

The course uses two levels of AI help. Use the smaller, faster model for simple questions. Use the larger, slower model when the problem is unclear, important, or still failing after a careful attempt.

| Work | Smaller model | Larger model |
|---|---|---|
| Definitions, short quizzes, and simple questions | Default | Use when the explanation is still unclear |
| First hints and small examples | Default | Escalate after repeated failure |
| Test ideas and formatting checks | Default | Review if tests conflict with requirements |
| One small error | First diagnosis | Repeated or wider failure |
| IAM, secrets, public networking, billing, or deleting resources | Explain terms only | Review before taking action |
| Architecture, security, cost, reliability, and final assessment | Not enough on its own | Default |

## Decision loop

```text
Learner attempt -> smaller model hint -> verification
  pass -> continue or extend
  fail once -> next bounded hint
  fail twice, conflict, or high risk -> larger-model review
  learner explains -> check-in records decision
```

Record the hint level, AI level, suggestion, evidence, and whether you accepted or changed the suggestion. AI cannot mark an activity complete for you. You need the required work and a passing check.
