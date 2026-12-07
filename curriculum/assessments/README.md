# How progress is checked

An assessment is a small proof of learning. It may be code, a diagram, a Console record, or an explanation. The goal is to show what you can do, not to collect perfect notes.

## Assessment types

| Type | Purpose | Example |
|---|---|---|
| Retrieval check | Confirm basic understanding | Define a security group and compare it with a network ACL |
| Atomic coding problem | Test isolated algorithmic reasoning | Count status codes with a dictionary |
| Console lab | Test safe service operation | Create, inspect, verify, and delete a private S3 bucket |
| Build assessment | Test implementation | Add persistence to the Notes API |
| Failure assessment | Test diagnosis | Recover from a failed health check or denied permission |
| Design assessment | Test trade-offs | Choose DynamoDB or RDS for the Notes API |
| Delivery assessment | Test repeatability | Deploy from a clean checkout and roll back |
| Capstone review | Test integrated engineering judgment | Explain, operate, secure, and improve the platform |

## Weekly assessment record

Every weekly record must include:

```text
Objective:
Task:
Constraints:
Artifact:
Verification command or evidence:
Expected result:
Observed result:
Explanation without notes:
Trade-off:
Remaining question:
```

## Project evidence record

For the Notes API and every cloud lab, also record:

```text
Environment: local / Floci / AWS
Region:
Service or resource:
What was verified:
What was not verified:
Cleanup completed:
Cost or cost limit:
```

This separates a local learning result from an AWS result.

## Rubric

Use this scale when reviewing your work:

| Criterion | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Understanding | Cannot define the topic | Defines some terms | Explains the normal path | Explains normal and failure paths |
| Implementation | No working artifact | Works only with guidance | Works independently | Works from a clean checkout |
| Verification | No check | Manual check only | Automated check exists | Automated check covers edge and failure cases |
| Operations | Cannot inspect behavior | Can read basic output | Can diagnose a known failure | Can detect, diagnose, recover, and document |
| Security | Unsafe defaults | Identifies obvious risks | Applies least privilege | Verifies and monitors the control |
| Trade-offs | Gives one answer | Gives a reason | Compares alternatives | Defends a decision with measurable constraints |
| Communication | Unclear explanation | Lists steps | Explains cause and effect | Explains clearly to a technical audience |

For the final assessment, aim for at least 2 in every category and 3 in Verification, Security, and Operations. If a score is lower, repeat the related activity and record the next step.

## Final capstone assessment

The learner must:

1. Build the Notes API from a clean checkout.
2. Run automated unit, integration, and smoke checks.
3. Show the Console or local environment and identify each component.
4. Explain the request, network, identity, storage, and logging paths.
5. Inject one application failure and one permission or network failure.
6. Recover the service and record the incident.
7. Demonstrate infrastructure recreation from Terraform.
8. Explain cost, security, reliability, and performance decisions.
9. Show the final commit history and daily check-ins.
