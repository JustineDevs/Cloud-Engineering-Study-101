# Module 13: Capstone and communication

Use the [Reliable Notes API](../../projects/reliable-notes-api/) as the capstone artifact. The final evidence should include its test output, one recovery record, one security record, one architecture decision, and a clear statement of what was verified locally, with Floci, or in AWS.

**Objective:** Build, explain, operate, and improve the Reliable Notes API from a clean checkout.

| Stage | Activity | Evidence | Adaptive route |
|---|---|---|---|
| Diagnose | Complete the 30-question retrieval check and list the three weakest domains. | Score and gap plan | Below 60% in a domain: revisit its module and repeat its verification. Above 85%: write interview questions for a peer. |
| Scaffold | Rehearse the build, request path, identity path, failure drill, and cleanup using a timed checklist. | Rehearsal record | Stuck: split the rehearsal into build, operate, and explain sessions. Ready early: remove the checklist and perform a cold run. |
| Practice | Build from a clean checkout, run tests, inject two failures, recover, and reproduce infrastructure. | Demo, logs, tests, recovery evidence, final commit | Any missing evidence sends the learner back to the relevant module, not straight to final submission. |
| Transfer | Present the architecture, decisions, trade-offs, postmortem, and next improvement. | Portfolio README, final assessment, and teach-back | Extension: conduct an adversarial review and revise one ADR. |

**Tutor questions:** What can you prove? What remains unverified? Which decision would you revisit with more traffic, users, or budget?

## Detailed execution guide

### Activity 1 — Diagnose: find the three weakest domains (30 minutes)

Complete the retrieval assessment without notes. Group missed answers by ontology area: objective, subject, activity method, assessment, operations, security, or communication. Turn the three weakest areas into a recovery plan with source module links.

**Verification:** Every gap has an action and a proof condition. Do not replace a missing artifact with a confidence rating.

### Activity 2 — Scaffold: rehearse the capstone (60 minutes)

Perform five short rehearsals: clean build, request path, identity path, failure drill, and cleanup. Use a timer and record where you needed notes, a hint, or external help. Remove the checklist for a second cold run.

**Model route:** Smaller model runs retrieval questions and checklist validation. Larger model reviews cross-domain explanations and high-risk changes.

### Activity 3 — Practice: complete the evidence run (120 minutes)

From a clean checkout, build the service, run unit/integration/smoke checks, inspect the environment, inject one application failure and one permission or network failure, recover, recreate infrastructure, and prove cleanup. Capture artifact names, commands, outputs, and unresolved limitations.

**Pass condition:** The run is reproducible, every final claim has evidence, local/Floci and AWS results are labeled, and no secret or uncontrolled cost is introduced.

**Extension:** Ask a reviewer to attack one architecture decision and revise the ADR only if evidence supports it.

### Activity 4 — Transfer: present and defend the project (60 minutes)

Present the problem, request flow, architecture, identity, storage, observability, delivery, failure recovery, security, cost, and next improvement. Answer why each major alternative was rejected. Finish with a postmortem and portfolio summary.

**Adaptive decision:** Missing evidence routes back to the owning module. A complete demonstration enters final assessment. A high-performing learner performs an adversarial interview and documents what would change at ten times the traffic.
