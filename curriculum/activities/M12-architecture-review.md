# Module 12: Production-shaped architecture

**Objective:** Design, test, and defend a reliable architecture using measurable constraints.

| Stage | Activity | Evidence | Adaptive route |
|---|---|---|---|
| Diagnose | Recall the six Well-Architected pillars and identify one concern for the Notes API under each. | Pillar review | Below 60%: use one pillar at a time. Above 85%: identify conflicts between pillars. |
| Scaffold | Draw the current architecture, then add one load and one failure scenario. | Annotated architecture diagram | Stuck: start with request, identity, data, and operations paths. Ready early: add a regional failure assumption. |
| Practice | Run a bounded load test, inspect latency/errors, and improve one bottleneck without hiding the evidence. | Load-test result and change record | Failed test: reduce load and verify the test itself before changing architecture. |
| Transfer | Conduct a design review and defend cost, reliability, security, and performance choices. | Review notes and ADR | Extension: compare two architectures against the same constraints. |

**Tutor questions:** What constraint drives this choice? What fails first? What measurement would change your decision?

## Detailed execution guide

### Activity 1 — Diagnose: review the six pillars (25 minutes)

For operational excellence, security, reliability, performance efficiency, cost optimization, and sustainability, write one concern, one measurement, and one design decision for the Notes API.

**Verification:** Explain one conflict, such as higher redundancy increasing cost, and name the constraint that resolves it.

### Activity 2 — Scaffold: annotate the current architecture (45 minutes)

Draw request, identity, network, compute, data, queue, observability, delivery, and cleanup paths. Add one expected load scenario and one failure scenario. Mark every assumption that has not been tested.

**Adaptive route:** Missing a path returns to the relevant module. A complete diagram adds return traffic and operator actions.

### Activity 3 — Practice: run a bounded load and improve one bottleneck (90 minutes)

1. Define request rate, duration, payload, success criteria, and safety limit.
2. Run the smallest load that can reveal behavior.
3. Record throughput, latency, errors, resource signals, and cost implications.
4. Change one bottleneck or configuration.
5. Rerun the same load and compare results.

**Pass condition:** The test is repeatable, the change is isolated, and improvement is supported by measurements rather than intuition.

**Extension:** Compare two architectures against the same constraint set.

### Activity 4 — Transfer: conduct the design review (45 minutes)

Present the architecture, measurements, risks, alternatives, cost, security, reliability, and rollback. Record reviewer questions and update one ADR.

**Adaptive decision:** A weak pillar sends you back to its source module. A defensible review advances to M13. A ready learner adds a regional or dependency failure.
