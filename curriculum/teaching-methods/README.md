# How you learn

The course is built around doing. Reading and videos can prepare you, but a session is complete when you try something, check the result, and explain what happened.

## Standard lesson cycle

| Stage | Activity | Output |
|---|---|---|
| Retrieve | Recall the previous concept without notes | Five written questions or a short explanation |
| Model | Study one bounded concept and inspect an official example | Concept note with vocabulary |
| Demonstrate | Follow one small guided Console, CLI, or local lab | Working example |
| Practice | Change the example or solve a constrained problem | Personal implementation |
| Break | Introduce one controlled failure or invalid input | Failure observation |
| Repair | Diagnose, fix, and rerun the check | Passing verification |
| Explain | Teach the result in plain language | Short explanation or diagram |
| Reflect | Record uncertainty and the next action | Daily check-in |

## Four activity stages

Each module has four stages: Diagnose, Scaffold, Practice, and Transfer. In plain language: find out what you know, follow a small example, work independently, and use the idea in the Notes API. See the [activity guide](../activities/README.md) and the linked Module 00–13 files.

Each activity uses a five-level hint ladder: prompt, concept hint, shape hint, worked micro-example, and model check. The learner records the highest hint used. Retrieval score, verification quality, and explanation quality choose the next path:

- **Support:** narrow the task, review the prerequisite, and repeat with one additional scaffold.
- **Standard:** continue with the next activity and normal constraints.
- **Extension:** add an edge case, failure injection, cost constraint, or design review.

An AI tutor asks one question at a time, waits for your result or observation, and gives the smallest useful hint. It should not give you a complete solution before your first attempt.

## Methods used

### Console walkthrough

The learner first uses the AWS Console to locate a service, read its settings, create a small resource, inspect it, and delete it. The learner records the Region, resource name, permissions, verification result, and cleanup result.

### Local-first build

The learner implements the core idea with Python primitives before using an AWS SDK or Terraform. This keeps the algorithm visible and makes it possible to practice without account cost.

### Service mapping

After the local solution works, the learner maps each part to AWS. For example, a local dictionary becomes a DynamoDB access pattern, a local log becomes a CloudWatch log event, and a local worker queue becomes an SQS design.

### Failure injection

The learner deliberately creates one safe failure, such as an invalid port, missing environment variable, denied IAM action, bad route, failing health check, or duplicate queue message. The learner must identify the symptom, cause, fix, and prevention.

### Retrieval and teach-back

At the end of the session, the learner explains the concept without notes. AI can ask questions, but the learner must produce the final explanation.

### AI-assisted review

AI may provide definitions, hints, test cases, threat-model questions, and review comments. The learner owns the implementation, checks sources, inspects diffs, and runs verification before accepting a suggestion.

## Session contract

Each session must produce one of the following: code, a test, a diagram, a Console lab record, an architecture decision, a runbook, or a postmortem. Every artifact must include its verification method.

Each session must also record the module, activity stage, hint level, result, explanation without notes, and next adaptive step in the daily check-in.
