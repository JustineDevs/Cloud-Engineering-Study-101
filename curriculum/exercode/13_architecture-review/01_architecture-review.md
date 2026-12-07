---
name: Production-shaped architecture
availableLanguageIds:
  - python
---

# Production-shaped architecture

Review operational excellence, security, reliability, performance efficiency, cost optimization, and sustainability together. A trade-off is a choice where improving one concern affects another.

```python
decision = {"redundancy": "higher", "cost": "higher", "availability": "higher"}
print(decision)
```

```yaml question
id: architecture_measurement
type: select
question: What makes an architecture decision testable?
options:
  - 'A constraint, a measurable outcome, and a review trigger'
  - 'A service name without assumptions'
  - 'A diagram with no traffic path'
  - 'A cost estimate with no workload'
answerIndex: 0
hint: A decision needs a condition that could change it.
explanation: Constraints and measurements make trade-offs reviewable.
```

Draw request, identity, network, compute, data, queue, observability, delivery, and cleanup paths. Run a bounded load test, isolate one bottleneck, change one variable, rerun, and compare. Present the architecture decision record with measurements and alternatives.
