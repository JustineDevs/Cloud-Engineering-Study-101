# Module 00: Account safety and Console orientation

**Objective:** Navigate the AWS Console safely and prove that the account, Region, budget, identity, and cleanup process are understood.

**New project evidence:** Create `notes/account-safety.md` using the checklist in [the starter API documentation](../../projects/reliable-notes-api/docs/engineering-records.md). Do not use real credentials in the repository.

| Stage | Activity | Evidence | Adaptive route |
|---|---|---|---|
| Diagnose | Without opening AWS, label account, Region, service, resource, identity, and billable action. | Six definitions and a cost-risk prediction | Below 60%: use the glossary and draw the account boundary. Above 85%: explain why Region selection changes the resource view. |
| Scaffold | Open the Console, select a Region, find IAM and billing tools, and inspect without creating resources. | Console orientation record with timestamp and Region | Stuck: follow one screen at a time and capture the next button's purpose. Ready early: repeat using a second Region and explain the difference. |
| Practice | Create the smallest safe local/Floci lab; if using AWS, create only a budget-controlled resource, tag it, inspect it, and delete it. | Lab record, tags, verification, cleanup evidence | Failed cleanup: stop and perform the cleanup checklist before any new lab. |
| Transfer | Write the account safety checklist for the Reliable Notes API. | Signed checklist and teach-back | Extension: identify three actions that require explicit confirmation before execution. |

**Tutor questions:** What can create cost? Which Region are you in? How will you prove cleanup? What identity is performing the action?

## Detailed execution guide

### Activity 1 — Diagnose: draw the account boundary (20 minutes)

**Scenario:** You have joined a team and received access to an AWS account. Before touching the Console, you must explain what is global, what is Region-specific, what can cost money, and what can change state.

**Steps:**

1. Create a six-row table for account, Region, identity, service, resource, and action.
2. For each row, write a plain-language definition and one concrete example.
3. Mark each example as read-only, potentially billable, or destructive.
4. Predict what evidence would prove that an action succeeded and what evidence would prove cleanup.

**Expected result:** You can describe the difference between inspecting an EC2 instance, creating one, and deleting one. You can name the active Region and identity before opening a lab.

**Scaffold:** Prompt: “What changes state?” Concept hint: global versus Regional. Shape hint: `actor -> action -> resource -> Region -> evidence`. Micro-example: classify listing an S3 bucket. Model check: compare your table only after recording it.

**Model route:** A smaller model may quiz definitions and classify actions. A larger model reviews cost, identity, and destructive-operation risks only after your table exists.

**Verification and assessment:** Score 6/6 definitions, correctly classify at least 5/6 actions, and give a two-minute explanation without notes. Record the table in the check-in.

### Activity 2 — Scaffold: Console orientation without creation (30 minutes)

**Starting state:** Browser open, no resource creation permitted.

**Steps:**

1. Open the AWS Console and record account alias/ID as permitted, active identity, Region, and timestamp.
2. Locate the Region selector, IAM, Billing/Cost Management, CloudTrail, and the service search box.
3. Open each area in read-only mode. Write what question the page answers and what action could change state.
4. Switch to a second Region and confirm which views change and which identity/account facts remain stable.

**Expected observation:** Service resources are often Region-scoped, while account identity and some billing views are account-scoped. The Console must never be treated as proof of cleanup without checking the resource list and billing signal.

**Failure recovery:** If the wrong Region is selected, stop, record the mismatch, switch back, and repeat the observation. Do not create a compensating resource.

**Verification:** Complete a Console lab record with Region, page, observation, permission state, and screenshot or timestamp evidence.

### Activity 3 — Practice: safe lab and cleanup (45 minutes)

**Preferred path:** Use Floci/local emulation first. Use AWS only when budget, tags, permissions, and cleanup are ready.

1. Write a lab plan naming the service, Region, resource name, tags, expected cost, and cleanup command/action.
2. Create the smallest resource or local equivalent.
3. Inspect it and capture the resource identifier and status.
4. Perform one read operation that proves it is usable.
5. Delete it, refresh the resource list, and confirm the expected absence.

**Pass condition:** Creation, inspection, verification, and cleanup are all evidenced. A missing cleanup proof is a retry, not a pass.

**Extension:** Add a second Region or an intentionally denied action and explain why the denial is safer.

### Activity 4 — Transfer: write the project safety gate (25 minutes)

Write `notes/account-safety.md` with a preflight checklist, change checklist, verification checklist, and cleanup checklist for the Reliable Notes API. Teach it aloud as if onboarding a teammate.

**Adaptive decision:** Retrieval below 60% or any cleanup failure repeats Activities 1–2. A clean lab with a clear explanation proceeds to M01. A clean lab finished early adds an explicit approval step for billable or destructive changes.
