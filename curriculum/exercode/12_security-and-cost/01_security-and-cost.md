---
name: Security, secrets, audit, and cost
availableLanguageIds:
  - python
---

# Security, secrets, audit, and cost

Threat modeling starts with assets, boundaries, threats, controls, evidence, and residual risk. A control is not proven merely because a configuration field exists.

```python
finding = {"asset": "notes", "threat": "public read", "control": "deny public access"}
for key, value in finding.items():
    print(f"{key}: {value}")
```

```yaml question
id: security_control
type: select
question: Which evidence best proves a permission control?
options:
  - 'The required action succeeds and an unrelated action is denied'
  - 'The policy file is large'
  - 'A secret is printed in logs'
  - 'No test was run'
answerIndex: 0
hint: Test both allowed and disallowed behavior.
explanation: Behavioral evidence shows the control has the intended boundary.
```

Inspect unsafe choices such as broad IAM, public storage, hard-coded secrets, open ingress, missing encryption, and missing audit. Fix three, test each control, estimate its cost, and document residual risk. Never commit secrets.
