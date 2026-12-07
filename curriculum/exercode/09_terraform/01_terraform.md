---
name: Terraform and infrastructure as code
availableLanguageIds:
  - python
---

# Terraform and infrastructure as code

Infrastructure as code declares desired resources in versioned files. A plan previews changes. Apply performs them. State records managed relationships. Drift is a difference between declared and actual state.

```python
desired = {"port": 8000}
actual = {"port": 8080}
print(desired != actual)
```

```yaml question
id: terraform_plan
type: select
question: What is the main purpose of a Terraform plan?
options:
  - 'Preview intended changes before applying them'
  - 'Guarantee that permissions are correct'
  - 'Delete every resource immediately'
  - 'Replace automated verification'
answerIndex: 0
hint: Plan comes before apply.
explanation: A plan is a reviewable preview, not a guarantee that apply will succeed.
```

Declare one small Floci/local resource, validate, plan, apply, inspect, change, and destroy it. Then create Notes API modules with variables and outputs. Record the blast radius, state location, secrets risk, and evidence for every apply.
