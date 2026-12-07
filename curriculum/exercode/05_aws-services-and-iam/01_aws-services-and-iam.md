---
name: AWS service selection and IAM
availableLanguageIds:
  - python
---

# AWS service selection and IAM

Choose a service from the workload responsibility: compute runs code, object storage stores objects, a database serves structured access patterns, and IAM controls identity actions. An IAM policy describes a principal, effect, action, resource, and optional condition.

```python
policy = {"effect": "Allow", "action": "notes:Read", "resource": "notes/123"}
print(policy["effect"], policy["action"], policy["resource"])
```

```yaml question
id: iam_principal
type: select
question: What does the principal identify in an IAM request?
options:
  - 'The identity making the request'
  - 'The storage format'
  - 'The HTTP response body'
  - 'The availability-zone count'
answerIndex: 0
hint: Ask who is acting.
explanation: The principal is the identity or role making the request.
```

Read a policy without changing it. Predict one allowed and one denied action, test the prediction in Floci or a simulator, and narrow the policy rather than granting `*`. For a live lab, record identity, Region, resource ARN, expected decision, observed decision, and cleanup.

```yaml question
id: iam_least_privilege
type: select
question: What is the strongest evidence for least privilege?
options:
  - 'Required actions pass and an unrelated action is denied'
  - 'The policy contains many actions'
  - 'The policy grants all resources'
  - 'The policy has no test record'
answerIndex: 0
hint: Test both what must work and what must not work.
explanation: 'Least privilege is behavioral: required access works while unrelated access is rejected.'
```
