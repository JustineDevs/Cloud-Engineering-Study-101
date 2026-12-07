# Module 04: AWS services, IAM, S3, and EC2

**Objective:** Choose basic AWS services and apply least-privilege reasoning before creating resources.

| Stage | Activity | Evidence | Adaptive route |
|---|---|---|---|
| Diagnose | Match compute, object storage, identity, and image registry needs to service categories. | Service-mapping quiz | Below 60%: compare one service pair at a time. Above 85%: add availability, cost, and operational ownership. |
| Scaffold | Inspect an IAM identity and policy, then use a safe S3/Floci lab to create, read, tag, and remove an object. | Policy reading notes and lab record | Stuck: identify principal, action, resource, and condition separately. Ready early: predict a denied action before testing it. |
| Practice | Write a least-privilege policy for the Notes API and verify allowed and denied actions. | Policy file, review, test evidence | Failed denial: narrow the action/resource and rerun the test. |
| Transfer | Explain the deployment choice between EC2, containers, and managed services. | Service decision record | Extension: compare operational burden and failure modes. |

**Tutor questions:** Who is the principal? What exact action is allowed? What resource is addressed? What happens if the Region or ARN is wrong?

## Detailed execution guide

### Activity 1 — Diagnose: choose a service by responsibility (25 minutes)

**Scenario:** The Notes API needs compute, object storage, identity, and an image location. Choose categories before naming products.

1. Write the workload requirement, not the service name.
2. Compare EC2, containers, and a managed compute option by control, operations, and cost.
3. Compare S3, DynamoDB, and RDS by data shape and access pattern.
4. For each selection, state one reason to reject the alternatives.

**Verification:** Correctly match at least 5/6 requirements and defend one trade-off. A smaller model can quiz service responsibilities; a larger model reviews the final decision.

### Activity 2 — Scaffold: read and test an IAM policy (40 minutes)

1. Identify principal, action, resource, effect, and condition in a policy.
2. Predict one allowed and one denied request.
3. Run the safe local/Floci test or inspect a policy simulator result.
4. Compare prediction with observation and explain any mismatch.

**Failure recovery:** If an action is broader than intended, narrow the action first, then the resource, then add conditions. Do not solve a denial by granting `*`.

### Activity 3 — Practice: least-privilege Notes API access (60 minutes)

Write a policy that permits only the Notes API operations required for its current stage. Verify allowed reads/writes and denied unrelated actions. Record identity, Region, resource identifier, request, expected decision, observed decision, and cleanup.

**Pass condition:** The policy passes required actions and rejects at least one intentionally unrelated action. No secret is placed in source control.

**Extension:** Add temporary credentials or a role assumption and document the trust boundary.

### Activity 4 — Transfer: explain the service map (25 minutes)

Create a one-page service map showing compute, identity, storage, registry, and logs. For each arrow, name the permission and failure mode. Teach it without notes.

**Adaptive decision:** Permission confusion repeats Activity 2. A correct denial test advances to M05. A ready learner reviews another policy and writes one finding.
