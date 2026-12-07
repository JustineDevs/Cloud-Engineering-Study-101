# How the course files connect

This directory is the course map behind the scenes. It connects each goal to its topic, activity, saved work, check, resource, and calendar entry. You usually do not need to edit it. It is here so the course stays organized as it grows.

The word “ontology” here means a shared list of things and the relationships between them. It is a practical project map, not a claim of formal compliance with an external standard.

| Reference | Role in this project | Local records |
|---|---|---|
| CURONTO | Map learning units, outcomes, benchmarks, and gaps | `LO-*`, module IDs, objective links |
| OLOUD | Connect resources, timelines, prerequisites, and learner navigation | resource links, calendar, module dependencies |
| BBC Curriculum Ontology | Describe stages, subjects, fields, and learning objects | phases, subjects, concepts, artifacts |
| XCRI-CAP | Provide stable course, requirement, and delivery vocabulary | syllabus, manifest, workload, assessments |

## Local semantic model

```text
Course -> Syllabus -> Module -> Activity -> Artifact
                         |          |          |
                    Objective   Resource   Assessment
                         |
                    Prerequisite
```

Every module must link to an objective, subject, prerequisite, activity, artifact, assessment, resource, schedule block, adaptive rule, and model route. A resource alone is never completion evidence. Local/Floci and AWS results must be labeled separately.
