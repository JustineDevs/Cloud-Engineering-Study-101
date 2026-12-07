# Your study activities

This directory contains the actual things you will do. Each module is a small group of practice tasks. You can complete most tasks on your computer with Floci. Use AWS only when the activity says it is safe and affordable.

Start with [Module 00](M00-account-safety.md). Then continue through the modules in order. The [activity manifest](activity-manifest.md) is a reference list for the whole course. You do not need it for your first session.

## How to use a module

Each module has four activities. They move from a first attempt to independent work. Finish the current activity when its evidence condition is met, even if that takes less or more time than planned.

| Stage | Learner action | Evidence | If stuck | If ready early |
|---|---|---|---|---|
| 1. Diagnose | Say what you already know and make a small first attempt | Your prediction and first attempt | Review the prerequisite and use a hint | Explain the idea without notes |
| 2. Scaffold | Follow a small example, then change one thing | Changed example and observation | Use the next hint or make the task smaller | Reproduce it without the guide |
| 3. Practice | Complete a task on your own | Code, diagram, or lab record plus a check | Return to the smallest failing step | Add an edge case or failure |
| 4. Transfer | Use the idea in the Notes API and explain one choice | Weekly result and explanation | Complete the recovery steps before retrying | Review another design and suggest an improvement |

### A simple example

For a request-flow activity, you might first predict what happens when you open a web page. Then you run a tiny local server, send it a request, and look at the response. If the response is wrong, you check one part at a time: the address, the program, or the data. Finally, you write two or three sentences explaining the path. That is a complete learning session.

## Scaffold levels

Every activity uses the same support ladder:

1. **Prompt:** restate the goal and constraints in your own words.
2. **Concept hint:** name the relevant principle, command, or Python primitive.
3. **Shape hint:** show the input/output shape, diagram boundary, or pseudocode.
4. **Worked micro-example:** solve a smaller version, then change it.
5. **Model check:** compare with the reference only after recording your attempt.

Record the highest hint used in the daily check-in. Needing a hint is normal; repeating the same hint level across two attempts triggers a review activity.

## Adaptive decision rules

Use the first attempt and verification evidence to choose the next path.

| Signal | Support path | Standard path | Extension path |
|---|---|---|---|
| Retrieval score | 0–59% | 60–84% | 85–100% |
| Verification | Fails or is missing | Passes happy path | Passes edge and failure cases |
| Explanation | Cannot explain cause and effect | Explains the normal path | Explains normal, failure, and trade-off paths |
| Next action | Repeat with narrower scope and one extra scaffold | Continue to the next activity | Add a constraint, failure injection, or architecture review |

Do not use the extension path to skip a missing prerequisite. A learner can be advanced in one topic and supported in another.

## Intelligent tutoring script

Use these prompts during a session. The tutor asks one question at a time and waits for evidence before giving the next hint.

- **Diagnose:** “What do you already expect to happen, and what observation would prove you wrong?”
- **Locate:** “Which boundary is failing: input, process, network, identity, storage, or delivery?”
- **Hint:** “Would a list, dictionary, set, exception, log, or diagram make the next step visible?”
- **Check:** “What exact command, test, screenshot, or artifact verifies your claim?”
- **Transfer:** “How does this local behavior map to an AWS service, and what changes operationally?”
- **Reflect:** “What did you understand, what remained uncertain, and what will you test next?”

AI may ask questions, provide definitions, generate test ideas, and critique explanations. It must not replace the learner's first attempt. For weeks 1–4, do not request a complete solution. From week 5 onward, use AI according to the progression in the main curriculum and inspect every generated change.

## Completion record

Each activity must leave a check-in entry containing:

```text
Date:
Module:
Activity:
Objective:
Initial prediction:
Hint level used: 0–5
Artifact:
Verification:
Result: pass / retry / support review / extension
Explanation without notes:
Next adaptive step:
```

## Modules

| Module | Topic | Activity file |
|---:|---|---|
| 0 | Account safety and Console orientation | [Module 00](M00-account-safety.md) |
| 1 | Linux, networking, Git, and HTTP | [Module 01](M01-request-flow.md) |
| 2 | Python and atomic problem solving | [Module 02](M02-python-problem-solving.md) |
| 3 | Docker and reproducible execution | [Module 03](M03-docker.md) |
| 4 | AWS services, IAM, S3, and EC2 | [Module 04](M04-aws-services-and-iam.md) |
| 5 | VPC and traffic paths | [Module 05](M05-vpc-and-networking.md) |
| 6 | Data and recovery | [Module 06](M06-data-and-recovery.md) |
| 7 | Observability and incidents | [Module 07](M07-observability.md) |
| 8 | Terraform and infrastructure as code | [Module 08](M08-terraform.md) |
| 9 | CI/CD and release safety | [Module 09](M09-cicd.md) |
| 10 | Queues, retries, and scaling | [Module 10](M10-queues-and-scaling.md) |
| 11 | Security, secrets, audit, and cost | [Module 11](M11-security-and-cost.md) |
| 12 | Production-shaped architecture | [Module 12](M12-architecture-review.md) |
| 13 | Capstone and communication | [Module 13](M13-capstone.md) |
