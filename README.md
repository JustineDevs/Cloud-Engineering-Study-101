# Cloud Engineering 101

## AWS study project

This project is a 90-day study plan for learning cloud engineering with AWS. It uses one practical project, a small Notes API, to connect the ideas in the study materials.

The plan starts with Python, Linux, networking, and Git. It then moves through Docker, AWS services, Terraform, CI/CD, observability, security, and system design.

## Start here

| Step | File or folder | Purpose |
|---:|---|---|
| 1 | [`curriculum/curriculum.md`](curriculum/curriculum.md) | Read the full plan and weekly outcomes |
| 2 | [`calendar/aws-road-to-cloud-engineering-101.ics`](calendar/aws-road-to-cloud-engineering-101.ics) | Import 90 study sessions into Google Calendar |
| 3 | [`verification/verify_challenge.py`](verification/verify_challenge.py) | Run the terminal verification example |
| 4 | `projects/` | Keep code, labs, and project notes here |
| 5 | `notes/` | Keep daily logs, decisions, and review notes here |

## Project goal

Build and explain a Notes API that can be:

- run locally;
- packaged with Docker;
- deployed with infrastructure as code;
- monitored and tested;
- secured with least-privilege access; and
- restored after a simple failure.

Floci is the preferred local AWS emulator where it supports the service being studied. Use a real AWS account only with billing alerts, cleanup steps, and a clear limit on resource use.

## 12-week outline

| Weeks | Focus | Project result |
|---:|---|---|
| 1 | Linux, networking, Git, Python, and cloud terms | A working local health endpoint |
| 2 to 3 | Python, tests, Docker, and shell automation | A tested containerized API |
| 4 to 5 | IAM, S3, EC2, VPC, and load balancing | A secure deployment design |
| 6 to 7 | Storage, backups, logs, metrics, and incidents | Persistence and recovery checks |
| 8 to 9 | Terraform and CI/CD | A repeatable deployment workflow |
| 10 to 11 | Queues, scaling, secrets, security, and cost | A safer and more reliable design |
| 12 | System design and Well-Architected review | A capstone design review |

Week 13 is used for the final demo, portfolio notes, interview practice, and review.

## Daily study loop

Each weekday session takes about 90 minutes. Saturday is an integration session of about two hours. Sunday is a shorter review session.

1. Recall the previous session without looking at notes.
2. Study one bounded concept.
3. Build or change one small part of the project.
4. Run tests and the terminal verification script.
5. Write down what worked, what failed, and what remains unclear.

## Challenge format

Each coding problem should include:

| Part | What to write |
|---|---|
| Problem statement | One clear sentence |
| Input constraints | Types, limits, and invalid input rules |
| Algorithm | Python primitives before service SDKs |
| Output | The exact return value or exit behavior |
| Verification | Automated happy-path, edge-case, and invalid-input checks |

The first implementation should use simple Python structures such as lists, dictionaries, sets, loops, sorting, and exceptions. After that, connect the same idea to an AWS service or deployment task.

## AI use

Use AI in stages. During the first month, use it for definitions, questions, and feedback on explanations. Later, use it for hints, test cases, Terraform review, security review, and incident simulations. Read every generated change and keep the final design decisions in your own notes.

## Resources

- [roadmap.sh AWS roadmap](https://roadmap.sh/aws)
- [roadmap.sh Cloud Computing roadmap](https://roadmap.sh/cloud-computing)
- [roadmap.sh Python roadmap](https://roadmap.sh/python) and [Shell/Bash roadmap](https://roadmap.sh/shell-bash)
- [Docker](https://roadmap.sh/docker), [Terraform](https://roadmap.sh/terraform), [DevOps](https://roadmap.sh/devops), [Kubernetes](https://roadmap.sh/kubernetes), and [System Design](https://roadmap.sh/system-design) roadmaps
- AWS Skill Builder and official AWS documentation
- AWS Cloud Quest and Builder Labs
- AWS Well-Architected Framework
- Floci for local AWS-shaped experiments

## Current baseline

The related roadmap tabs currently show the following progress:

| Roadmap | Progress |
|---|---:|
| AWS | 0/116 |
| Cloud Computing | 0/118 |
| DevOps | 0/139 |
| Docker | 0/57 |
| Kubernetes | 0/67 |
| Terraform | 0/110 |
| Python | 0/87 |
| Shell/Bash | 0/174 |
| System Design | 0/147 |
| Data Structures and Algorithms | 5/107 |
| LeetCode | 3/142 |

## Completion check

The project is complete when you can build it from a clean checkout, explain its request and identity paths, show automated checks, recover from a seeded failure, explain its cost and security choices, and reproduce the setup from code.

Keep the work in small commits. Record decisions and unfinished items in `notes/`.
