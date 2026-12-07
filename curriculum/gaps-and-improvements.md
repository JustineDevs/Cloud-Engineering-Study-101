# Curriculum audit and improvement plan

This record explains what the course covers, what was missing, and what has now been added. It is based on the current AWS CloudOps Associate description, the AWS Well-Architected Framework, Google SRE guidance, OWASP Top 10:2025, and DORA delivery practices.

## Overall decision

The course is enough for a 90-day beginner-to-foundational project. It is not, by itself, enough to claim production-ready cloud-engineering experience or CloudOps Associate readiness. The learner must complete the working project and show evidence, not only read the modules.

## Coverage review

| Area | Before | Action in this project | Evidence to produce |
|---|---|---|---|
| AWS foundations | Present | Expanded account-safety checklist | MFA, budget, Region, tags, cleanup record |
| Runnable application | Described but missing | Added the Reliable Notes API starter | Working CRUD API and tests |
| Reliability targets | Mentioned but not measured | Added SLI/SLO guidance | Latency, error, availability, and recovery targets |
| Load and capacity | Mentioned briefly | Added a bounded load exercise | Before/after measurements and bottleneck note |
| Application security | IAM-focused | Added OWASP-aligned checks | Validation, access-control, secret, dependency, and logging evidence |
| Recovery | Backup-focused | Added RTO/RPO and failure drills | Recovery timeline and restored-service check |
| Delivery practice | CI/CD module exists | Added professional repository records | Issue, pull request, release, rollback, and runbook records |
| Local versus AWS proof | Mentioned | Added an evidence record format | Environment, Region, resource, verification, and cleanup |
| Reusable course | Not yet packaged | Added learner-template tools | Config, calendar generator, link checker, and copy instructions |

## Important boundaries

Kubernetes, multi-Region systems, service meshes, and advanced distributed-systems work remain follow-up courses. They are useful later but would make the first 90 days too broad.

The local Notes API deliberately has no authentication, authorization, TLS, or public-internet exposure. Those are later exercises. A local passing test must never be described as proof of AWS production security.

## External reference points

- [AWS Certified CloudOps Engineer - Associate](https://aws.amazon.com/certification/certified-cloudops-engineer-associate/) — operations, monitoring, security, networking, continuity, cost, and performance.
- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/) — operational excellence, security, reliability, performance efficiency, cost optimization, and sustainability.
- [Google SRE: Service Level Objectives](https://sre.google/sre-book/service-level-objectives/) — measurable indicators, targets, and service expectations.
- [Google SRE: Practices](https://sre.google/sre-book/part-III-practices/) — monitoring, incident response, testing, capacity planning, load balancing, and data integrity.
- [OWASP Top 10:2025](https://top10.owasp.org/2025/0x00_2025-Introduction/) — current application-security risks.
- [DORA capabilities](https://dora.dev/capabilities/) — delivery performance, feedback, and continuous improvement.

## Definition of enough

The learner can call the foundation complete when they can:

1. run the Notes API from a clean checkout;
2. explain a request from client to storage;
3. show automated tests and a terminal verification;
4. define and measure one SLO;
5. perform one safe failure and recovery drill;
6. identify and verify three security controls;
7. explain cost and cleanup decisions;
8. show a repeatable release and rollback path; and
9. explain what was local, Floci-tested, or verified in AWS.
