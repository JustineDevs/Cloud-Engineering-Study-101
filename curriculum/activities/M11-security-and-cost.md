# Module 11: Security, secrets, audit, and cost

**Objective:** Identify unsafe choices and replace them with verifiable controls.

**Project evidence:** Complete the [security practice checklist](../../projects/reliable-notes-api/docs/security-checklist.md). The starter API is local-only and intentionally lacks authentication, authorization, TLS, and rate limiting; record those as limitations rather than claiming they are solved.

| Stage | Activity | Evidence | Adaptive route |
|---|---|---|---|
| Diagnose | Classify threats across identity, network, data, supply chain, and cost. | Threat classification | Below 60%: use one asset/threat/control row at a time. Above 85%: rank by likelihood and impact. |
| Scaffold | Inspect a deliberately unsafe configuration and propose one control for each finding. | Findings table with evidence | Stuck: ask what could be read, changed, exposed, or billed. Ready early: add detection and response controls. |
| Practice | Fix three unsafe choices, remove hard-coded secrets, review permissions, and estimate cost drivers. | Corrected configuration, scan/check output, cost note | Failed control: prove the control with a denied or detected test. |
| Transfer | Present the threat model and explain the operational trade-offs. | Threat model and review record | Extension: map controls to AWS Well-Architected security and cost pillars. |

**Tutor questions:** What is the asset? Who can access it? How is the control verified? What is the cost of the control and of not having it?

## Detailed execution guide

### Activity 1 — Diagnose: identify assets and threats (25 minutes)

List the API, data, credentials, logs, artifacts, network boundary, and billing account as assets. For each, write a threat, likelihood, impact, and desired control.

**Verification:** Rank the top three risks and explain why they matter to this workload rather than merely naming generic security terms.

### Activity 2 — Scaffold: inspect unsafe choices (45 minutes)

Review an intentionally unsafe sample: broad IAM action, public storage, hard-coded secret, open ingress, unencrypted data, or missing audit. For each finding, identify the evidence, smallest repair, and verification test.

**Model route:** Smaller model helps classify findings. Larger model reviews any public exposure, secret handling, or permission change.

### Activity 3 — Practice: fix and prove three controls (75 minutes)

Choose three unsafe choices. Apply the smallest safe fix, rerun the application check, and perform a control-specific test: denied action, secret absence scan, restricted network request, encryption setting, or audit event. Record before, change, after, and residual risk.

**Pass condition:** Every claimed control has direct evidence. A configuration screenshot without a behavior test is incomplete where a behavior test is possible.

**Extension:** Estimate the cost of the control and the expected cost of the untreated risk.

### Activity 4 — Transfer: present the threat model (30 minutes)

Present assets, trust boundaries, threats, controls, evidence, residual risks, and owner. Map the decisions to security and cost principles without claiming a control is effective merely because it exists.

**Adaptive decision:** An unverified control repeats Activity 3. A complete threat model advances to M12. A ready learner conducts an adversarial review.
