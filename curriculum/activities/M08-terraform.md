# Module 08: Terraform and infrastructure as code

**Objective:** Provision, change, inspect, and destroy infrastructure from code while understanding state and drift.

| Stage | Activity | Evidence | Adaptive route |
|---|---|---|---|
| Diagnose | Predict the purpose of configuration, plan, apply, state, variable, and module. | Lifecycle sketch | Below 60%: use a plan/apply/state sequence. Above 85%: explain drift and state sensitivity. |
| Scaffold | Declare one small resource, inspect the plan, apply it, change it, and destroy it. | Plan/apply/destroy transcript | Stuck: reduce to one resource and one variable. Ready early: separate a reusable module. |
| Practice | Build modules for the Notes API environment and verify clean recreation. | Terraform files, plan, apply, destroy evidence | Failed plan: classify syntax, provider, permission, or state failure. |
| Transfer | Explain which infrastructure decisions should remain code-reviewed and why. | IaC review checklist | Extension: detect an intentional drift and repair it safely. |

**Tutor questions:** What will change before applying? Where is state? What happens if apply stops halfway?

## Detailed execution guide

### Activity 1 — Diagnose: predict the IaC lifecycle (25 minutes)

Put configuration, provider, plan, apply, state, resource, variable, module, and drift into a lifecycle diagram. Predict what happens when a resource is declared, changed, removed, or changed outside Terraform.

**Verification:** Explain why a plan is evidence of intended change, not proof that apply will succeed.

### Activity 2 — Scaffold: manage one resource (45 minutes)

1. Declare one small local/Floci resource and one variable.
2. Format and validate the configuration.
3. Review the plan and write what will change before applying.
4. Apply, inspect, change one property, and plan again.
5. Destroy and confirm the resource is absent.

**Failure recovery:** Classify errors as syntax, provider, permission, state, or resource failure. Fix one class at a time.

### Activity 3 — Practice: build reusable environment modules (75 minutes)

Create modules for the Notes API environment. Use variables for environment-specific values, outputs for useful identifiers, and a documented state location. Verify plan, apply, change, and destroy from a clean checkout.

**Pass condition:** The environment can be recreated from code and the plan is reviewed before every apply. Secrets are not committed to state or source without a documented protection plan.

**Extension:** Create intentional drift, detect it, and repair it without deleting unrelated resources.

### Activity 4 — Transfer: conduct an IaC review (30 minutes)

Review the module for naming, ownership, dependencies, state, blast radius, and destroy safety. Write one accepted improvement and one rejected alternative with reasons.

**Adaptive decision:** State confusion repeats Activity 2. Clean recreation and review advance to M09. A ready learner tests a partial apply or drift scenario.
