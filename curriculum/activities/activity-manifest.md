# Activity manifest

This is the coverage index for the activity layer. Every module has four activities: `diagnose`, `scaffold`, `practice`, and `transfer`.

| Module | Objective | Subject | Prerequisite | Evidence | Model route |
|---|---|---|---|---|---|
| M00 | [LO-02](../learning-objectives/LO-02-aws-console-safety.md) | Account and Console safety | Terminal basics | Safety checklist and lab record | Small recall; large risk review |
| M01 | [LO-01](../learning-objectives/LO-01-request-flow.md), [LO-04](../learning-objectives/LO-04-linux-shell-diagnostics.md) | Linux, network, HTTP | M00 | Diagram, endpoint, diagnostics | Small classification; large failure review |
| M02 | [LO-03](../learning-objectives/LO-03-python-fundamentals.md) | Python and algorithms | M01 | API, challenges, tests | Small hints; large repeated-failure review |
| M03 | [LO-05](../learning-objectives/LO-05-docker-reproducibility.md) | Docker and reproducibility | M02 | Dockerfile and smoke test | Small command help; large security review |
| M04 | [LO-06](../learning-objectives/LO-06-aws-service-selection.md), [LO-07](../learning-objectives/LO-07-identity-and-security.md) | AWS services and IAM | M00, M03 | Policy test and service decision | Small matching; large IAM review |
| M05 | [LO-08](../learning-objectives/LO-08-network-design.md) | VPC and traffic paths | M01, M04 | CIDR plan and failure report | Small boundary hints; large network review |
| M06 | [LO-12](../learning-objectives/LO-12-architecture-tradeoffs.md) | Storage and recovery | M02, M04 | Storage ADR and restore test | Small access-pattern quiz; large ADR review |
| M07 | [LO-09](../learning-objectives/LO-09-observability.md) | Observability and incidents | M01, M02, M05, M06 | Runbook and postmortem | Small signal classification; large incident review |
| M08 | [LO-10](../learning-objectives/LO-10-terraform-infrastructure.md) | Terraform and IaC | M04, M05 | Plan, apply, change, destroy | Small lifecycle recall; large state review |
| M09 | [LO-11](../learning-objectives/LO-11-delivery-pipeline.md) | CI/CD and rollback | M03, M07, M08 | Pipeline and rollback record | Small sequence checks; large release review |
| M10 | [LO-12](../learning-objectives/LO-12-architecture-tradeoffs.md) | Queues and scaling | M02, M06, M07 | Worker and duplicate test | Small terminology; large capacity review |
| M11 | [LO-07](../learning-objectives/LO-07-identity-and-security.md), [LO-12](../learning-objectives/LO-12-architecture-tradeoffs.md) | Security and cost | M04, M05, M07, M08 | Threat model and controls | Small finding classification; large security review |
| M12 | [LO-12](../learning-objectives/LO-12-architecture-tradeoffs.md) | Architecture and load | M06–M11 | Load result and design review | Small pillar recall; large architecture review |
| M13 | [LO-01](../learning-objectives/LO-01-request-flow.md)–[LO-13](../learning-objectives/LO-13-ai-assisted-engineering.md) | Capstone synthesis | M00–M12 | Clean build, recovery, demo | Small gap retrieval; large final assessment |

Before creating a new activity, search this manifest and the module directory. If a topic already exists, mark it as reinforcement and link the existing objective instead of duplicating it.

