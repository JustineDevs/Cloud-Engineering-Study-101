# Module 03: Docker and reproducible execution

**Objective:** Package the API so another person can build, run, inspect, and verify it with the same result.

| Stage | Activity | Evidence | Adaptive route |
|---|---|---|---|
| Diagnose | Predict the roles of image, container, port mapping, environment variable, and volume. | Concept map | Below 60%: compare image versus running container. Above 85%: explain why a container can be reproducible but not automatically secure. |
| Scaffold | Build a minimal image, run it, inspect logs, and change one configuration value. | Build/run transcript and observation | Stuck: use a one-process, one-port example. Ready early: run as a non-root user. |
| Practice | Dockerize the Notes API and run its smoke test from a clean directory. | Dockerfile, image tag, smoke-test output | Failure path: diagnose wrong port, missing environment, and stale image. |
| Transfer | Document the build boundary between source, image, runtime configuration, and AWS deployment. | Reproducibility note | Extension: add a health check and image-size review. |

**Tutor questions:** What is inside the image? What is supplied at runtime? Which command proves the container is serving the expected version?

## Detailed execution guide

### Activity 1 — Diagnose: separate build time from run time (20 minutes)

**Scenario:** A teammate says, “It works on my machine.” You must identify which parts belong in the image and which belong in runtime configuration.

1. Sort source code, dependencies, port, secret, environment variable, log, volume, and process into build-time or run-time.
2. Draw `source -> image -> container -> port mapping -> client`.
3. Predict what remains after a container is removed.
4. Identify one reproducibility risk and one security risk.

**Verification:** Explain image versus container, then predict the result of changing a runtime port without rebuilding.

### Activity 2 — Scaffold: build one small image (40 minutes)

1. Write a minimal Dockerfile for the health endpoint.
2. Build it with a visible tag and record the build context.
3. Run it with an explicit port mapping and environment value.
4. Inspect logs, process status, exposed port, and image metadata.
5. Stop and remove the container, then prove the image remains available.

**Expected observation:** The image is an immutable-ish package input to a container; port mapping is a runtime decision. A smaller model can help interpret one command output at a time.

**Failure recovery:** Diagnose wrong port, missing environment, stale image, and wrong working directory separately. Do not rebuild blindly after every failure.

### Activity 3 — Practice: containerize the Notes API (60 minutes)

**Constraints:** Explicit startup command, reproducible dependency installation, configurable port, health check, useful logs, and no secret baked into the image.

1. Add the Dockerfile and ignore unnecessary build context.
2. Build from a clean checkout.
3. Run the container and execute the smoke test against it.
4. Change one environment value and verify the behavior changes as intended.
5. Remove the container and rerun from the same image tag.

**Pass condition:** A clean checkout can build and smoke-test the same behavior without undocumented host state.

**Extension:** Run as a non-root user and compare image size before and after.

### Activity 4 — Transfer: document the deployment boundary (25 minutes)

Write a container runbook that identifies source, image, registry, runtime configuration, networking, logs, and cleanup. Map each item to a future AWS service or explicitly mark it local-only.

**Adaptive decision:** Missing runtime/build distinction repeats Activity 2. A passing smoke test and runbook proceeds to M04. A ready learner performs a deliberately stale-image test and diagnoses it.
