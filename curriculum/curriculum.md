# Road to Cloud Engineering 101 — AWS

## Target outcome

In 12 weeks, build and explain a small, secure, observable AWS-style platform: a Python service packaged with Docker, deployed with Terraform, fronted by a load balancer, backed by managed storage, monitored, and delivered through CI/CD. The goal is working engineering judgment—not memorizing 116 roadmap nodes.

Start date: 2026-12-08  
Duration: 90 days / 13 weeks  
Cadence: 90 minutes weekdays; 2 hours Saturday; 60–90 minutes Sunday review  
Primary lab: Floci/local emulation when supported; AWS Free Tier only after budgets, cleanup, and least-privilege controls are in place.

## Learning architecture

Each learning unit has four parts:

1. **Learning objective** — what you can explain or do without notes.
2. **Content and subject** — one tightly bounded concept, usually from the AWS, roadmap.sh, or official documentation resources.
3. **Teaching method** — retrieve, model, build, break, repair, and explain.
4. **Assessment** — a terminal-verifiable artifact plus a short oral/written explanation and a design trade-off.

Each day follows the same loop: 15 min retrieval, 20 min concept, 40 min build/challenge, 10 min verification, 5 min log. Saturdays are integration builds; Sundays are review, cleanup, and planning.

## Experiential / hyper-project structure

The whole course is one hyper-project: **Reliable Notes API**.

| Phase | Weeks | Project slice | Exit evidence |
|---|---:|---|---|
| Observe and model | 1 | Linux, networking, Git, Python, cloud vocabulary | architecture map and working local service |
| Build the smallest useful system | 2–3 | HTTP API, tests, Docker, shell automation | containerized API with automated checks |
| Make it cloud-shaped | 4–5 | IAM, VPC, EC2, S3, DynamoDB/RDS concepts | secure deployment diagram and local lab |
| Operate it | 6–7 | logs, metrics, alarms, backups, failure modes | incident runbook and recovery drill |
| Automate it | 8–9 | Terraform, CI/CD, immutable releases | repeatable environment from code |
| Scale and secure it | 10–11 | load balancing, autoscaling, queues, secrets, Well-Architected review | tested architecture decision record |
| Capstone and AI-assisted intermediate practice | 12–13 | full delivery, cost review, interview defense | demo, portfolio README, 30-question assessment |

## Weekly curriculum

| Week | Ontology / principles | Hands-on outcome | Assessment |
|---:|---|---|---|
| 1 | Processes, files, TCP/IP, DNS, HTTP, Git, cloud shared responsibility | Python health endpoint and shell diagnostics | Explain a request from browser to process |
| 2 | Python primitives, functions, errors, JSON, tests | Notes API in memory with CLI client | 5 atomic algorithm problems + pytest |
| 3 | Containers, images, ports, environment, reproducibility | Dockerized API and compose-like local run | Build/run/debug without copying commands blindly |
| 4 | Regions, AZs, IAM identities/policies, S3, EC2, billing | IAM policy reasoning and object-storage lab | Least-privilege policy review |
| 5 | VPC, subnets, routes, security groups, load balancers | Draw and emulate public/private traffic paths | Diagnose 5 network failures |
| 6 | DynamoDB/RDS, consistency, backups, caching | Persist notes and implement backup/restore | Choose storage with written trade-offs |
| 7 | Observability, SLOs, logs, metrics, alarms, incident response | Structured logs, metrics, failure injection | Restore service from a seeded incident |
| 8 | Infrastructure as code, state, modules, drift | Terraform modules for the environment | Destroy/recreate cleanly |
| 9 | CI/CD, artifact promotion, tests, rollback | Pipeline from commit to deployable artifact | Demonstrate failed deploy and rollback |
| 10 | Reliability, scaling, queues, retries, idempotency | Async note-processing worker | Prove duplicate delivery is safe |
| 11 | Security, secrets, encryption, threat modeling, cost | Threat model and cost/permission review | Fix three intentionally unsafe choices |
| 12 | Well-Architected six-pillar review, system design | Final architecture and load test | Design review with evidence |
| 13 | Synthesis, portfolio, interview, AI-assisted workflows | Capstone demo and postmortem | Rubric: build, explain, operate, improve |

## Atomic technical-problem contract

Every coding challenge must be isolated and directly executable:

**Problem statement:** one sentence describing the transformation.  
**Input constraints:** types, bounds, malformed-input policy, and complexity target.  
**Algorithm:** Python primitives first—loops, dicts, sets, lists, tuples, sorting, slicing, and exceptions.  
**Output:** exact return value or exit behavior.  
**Verification:** an automated terminal script with happy paths, edge cases, and one invalid case.

Example: “Given a list of log lines, return the three most common HTTP status codes.” Constraints: 0–100,000 lines; malformed lines ignored; O(n) counting plus O(k log k) ranking. Solution: `dict.get`, a loop, and `sorted`. Verification: `python -m pytest` plus a shell exit-code check.

Do not use an AWS SDK to hide the concept during the first pass. First implement the model with Python primitives; then map it to the service API.

## AI-assisted progression

- **Weeks 1–4:** no generated solutions. AI may define terms, quiz, and critique your explanation.
- **Weeks 5–8:** ask AI for hints, test cases, and failure hypotheses; write the implementation yourself.
- **Weeks 9–11:** use AI as pair reviewer for Terraform, IAM, shell, and incident analysis; require source links and inspect every diff.
- **Weeks 12–13:** use AI to simulate a reviewer/interviewer, generate adversarial tests, and compare architecture options. You remain the decision-maker.

## Resource stack

- roadmap.sh: AWS as the spine; Cloud Computing for concepts; Python and Shell/Bash for prerequisites; Docker, Terraform, DevOps, Kubernetes, and System Design only when the project reaches them; DSA/LeetCode as a small daily problem stream.
- AWS official training: Skill Builder, Cloud Quest, Builder Labs, certification-prep material, and Well-Architected Labs.
- Floci: local AWS-shaped experiments to reduce cost and improve repeatability; verify service support before committing a lab to it.
- Primary documentation: AWS service docs, AWS Well-Architected Framework, AWS CLI/Terraform provider docs.

## Completion rubric

Pass when you can: (1) build the service from a clean checkout, (2) explain the network and identity path, (3) show automated tests and terminal verification, (4) inject and recover from a failure, (5) justify storage/security/cost decisions, and (6) reproduce the environment from code. If a live AWS lab is unavailable, the local artifact and an explicit “not verified on AWS” note are acceptable.

The companion calendar file contains one event per day from 2026-12-08 through 2027-03-07.
