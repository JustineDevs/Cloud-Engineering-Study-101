# Module 09: CI/CD and release safety

**Objective:** Move a tested change through build, verification, release, deployment, and rollback.

| Stage | Activity | Evidence | Adaptive route |
|---|---|---|---|
| Diagnose | Order commit, test, package, artifact, deploy, health check, and rollback. | Release-flow diagram | Below 60%: use a linear sequence. Above 85%: add promotion and approval boundaries. |
| Scaffold | Run the project checks from a clean checkout and inspect a deliberately failing test. | Clean-run transcript and failure note | Stuck: run only the failing check, then rerun the complete suite. Ready early: add a smoke test. |
| Practice | Build a pipeline that tests, packages, verifies, and simulates a failed deployment and rollback. | Pipeline run and rollback evidence | Failed rollback: define the last known good artifact and recovery trigger. |
| Transfer | Explain why a green build is not proof of a healthy production release. | Release checklist | Extension: add artifact provenance and deployment permissions. |

**Tutor questions:** What is the smallest release unit? Which check protects the user? How is rollback different from fixing forward?

## Detailed execution guide

### Activity 1 — Diagnose: model the release flow (20 minutes)

Order commit, test, package, artifact, promotion, deploy, health check, approval, and rollback. Mark which steps are automatic, which require evidence, and which can change user traffic.

**Verification:** Explain why a green unit-test job is not the same as a healthy deployment.

### Activity 2 — Scaffold: run checks from a clean checkout (40 minutes)

1. Clone or copy the project into a clean directory.
2. Install only documented dependencies.
3. Run unit, integration, and smoke checks separately.
4. Break one test intentionally and observe the pipeline/check output.
5. Restore the test and rerun the full sequence.

**Model route:** Smaller model may suggest a missing check or interpret output. Larger model reviews release risk when deployment or credentials are involved.

### Activity 3 — Practice: simulate deploy and rollback (75 minutes)

Build a pipeline that tests, packages, identifies the artifact, deploys to a safe local/Floci target, performs a health check, and records the last known good version. Inject a failed release, stop promotion, and roll back to the known good artifact.

**Pass condition:** The failure is visible, the bad artifact is not promoted, rollback is reproducible, and the final health check passes.

**Extension:** Add artifact provenance, deployment approval, and a post-deploy smoke test.

### Activity 4 — Transfer: write the release checklist (25 minutes)

Document pre-release checks, artifact identity, deployment evidence, health criteria, rollback trigger, communication, and cleanup. Explain fixing forward versus rollback for this service.

**Adaptive decision:** A rollback gap repeats Activity 3. A successful clean run advances to M10. A ready learner adds a migration or incompatible API-change scenario.
