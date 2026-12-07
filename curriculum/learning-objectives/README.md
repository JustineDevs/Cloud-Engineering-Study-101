# Learning objectives

By the end of Cloud Engineering 101, the learner should be able to:

| ID | Objective | Evidence |
|---|---|---|
| [LO-01](LO-01-request-flow.md) | Explain how a request travels from a client through DNS, networking, a load balancer, an application, and storage. | Annotated request-flow diagram and oral explanation |
| [LO-02](LO-02-aws-console-safety.md) | Use the AWS Console safely to find services, inspect resources, select Regions, read status, and clean up resources. | Console lab record |
| [LO-03](LO-03-python-fundamentals.md) | Write small Python programs using functions, collections, exceptions, JSON, and tests. | Tested Notes API and atomic challenge solutions |
| [LO-04](LO-04-linux-shell-diagnostics.md) | Use Linux and Shell commands to inspect processes, files, ports, logs, and environment variables. | Diagnostic command sheet and terminal evidence |
| [LO-05](LO-05-docker-reproducibility.md) | Build and run a Docker image with controlled ports, configuration, and reproducible startup behavior. | Dockerfile, image run, and smoke test |
| [LO-06](LO-06-aws-service-selection.md) | Select and use AWS compute, storage, networking, and database services for a small workload. | Service comparison and working project slice |
| [LO-07](LO-07-identity-and-security.md) | Apply IAM least privilege, roles, temporary credentials, encryption, and secret handling. | Policy review and denied-action test |
| [LO-08](LO-08-network-design.md) | Design a VPC with public and private traffic paths and diagnose common network failures. | CIDR plan, route table map, and troubleshooting report |
| [LO-09](LO-09-observability.md) | Instrument an application with logs, metrics, alarms, and a basic service-level objective. | Dashboard, alarm test, and incident record |
| [LO-10](LO-10-terraform-infrastructure.md) | Provision infrastructure with Terraform and manage state, drift, variables, modules, and safe destruction. | Clean plan, apply, change, and destroy run |
| [LO-11](LO-11-delivery-pipeline.md) | Build a delivery pipeline that tests, packages, scans, deploys, verifies, and rolls back an application. | Pipeline run and rollback evidence |
| [LO-12](LO-12-architecture-tradeoffs.md) | Explain reliability, performance, cost, sustainability, and operational trade-offs. | Architecture decision records and Well-Architected review |
| [LO-13](LO-13-ai-assisted-engineering.md) | Work with AI as a reviewer and tutor without accepting unverified code or infrastructure changes. | Prompt log, reviewed diff, and test evidence |

## Objective levels

- **Recall:** define a term and identify the relevant AWS service.
- **Use:** complete a guided Console or local lab.
- **Explain:** describe the request path, permissions, and failure behavior.
- **Build:** produce a working artifact from a clean checkout.
- **Judge:** compare alternatives and defend a decision with evidence.
