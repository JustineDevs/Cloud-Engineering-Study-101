# Module 05: VPC and traffic paths

**Objective:** Design and diagnose public/private traffic paths with explicit routes and controls.

| Stage | Activity | Evidence | Adaptive route |
|---|---|---|---|
| Diagnose | Place VPC, subnet, route table, security group, load balancer, and target in a request diagram. | Labeled network map | Below 60%: use public/private and ingress/egress cards. Above 85%: include return traffic and health checks. |
| Scaffold | Emulate one allowed path and one blocked path locally or in Floci. | Path table and observed failure | Stuck: inspect one boundary at a time: route, port, identity, or target. Ready early: add a private backend. |
| Practice | Create a CIDR plan and diagnose five seeded network failures. | CIDR table, failure report, terminal evidence | Repeat any failure where symptom and cause were confused. |
| Transfer | Explain how the local traffic path becomes a VPC design for the Notes API. | Architecture diagram and trade-off note | Extension: justify a load balancer health-check policy. |

**Tutor questions:** Can the packet reach the subnet? Can the security group admit it? Can the target return the response? What evidence isolates the boundary?

## Detailed execution guide

### Activity 1 — Diagnose: build a packet-path model (25 minutes)

Draw a public client to private application path. Label VPC, CIDR, subnet, route table, security group, load balancer, target, and return path. Add a route failure, an ingress failure, and an unhealthy-target failure. For each, write the expected symptom and the first evidence to inspect.

**Verification:** A peer can follow your arrows and identify where a timeout, refusal, or unhealthy target originates.

### Activity 2 — Scaffold: emulate one allowed path (45 minutes)

1. Choose a small CIDR plan with non-overlapping subnets.
2. Represent public and private boundaries in a diagram or Floci lab.
3. Allow one known request and test it.
4. Block the port, route, and target separately.
5. Restore the path and rerun the check.

**Model route:** Smaller model suggests boundary questions; larger model reviews the design after two unresolved failures or any public exposure.

### Activity 3 — Practice: diagnose five seeded failures (70 minutes)

For each failure, record hypothesis, evidence command/observation, confirmed cause, repair, and prevention. Required cases: wrong CIDR, missing route, blocked ingress, blocked egress/return path, and failed health check.

**Pass condition:** All five reports distinguish symptom from cause and include a verification after repair. Never change two boundaries before observing the first change.

**Extension:** Add a private backend and justify why it cannot receive direct public traffic.

### Activity 4 — Transfer: defend the VPC design (25 minutes)

Present the traffic path, security boundary, and operational cost. Explain which parts are local assumptions and which require AWS verification. Record an architecture decision and an unresolved question.

**Adaptive decision:** Confused layers return to Activity 1. Five verified diagnoses advance to M06. A ready learner adds a load-balancer health-check failure.
