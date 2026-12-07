<h1>Cloud Engineering 101 <a href="https://aws.amazon.com/free/" title="Explore the AWS Free Tier"><img src="docs/assets/aws-logo-contrast.svg" alt="Explore the AWS Free Tier" width="72" style="vertical-align: middle; margin-left: 8px;" /></a> <a href="https://github.com/JustineDevs/Cloud-Engineering-Study-101" title="Repository visitor counter"><img src="https://visitor-badge.laobi.icu/badge?page_id=JustineDevs.Cloud-Engineering-Study-101" alt="Live repository visitor counter" style="vertical-align: middle; margin-left: 6px;" /></a></h1>

> [!NOTE]
> **Learner template:** [Create a ready-to-use copy on GitHub](https://github.com/JustineDevs/Cloud-Engineering-101-Learner-Template). Use GitHub’s **Use this template** button to create a separate learner repository with the full curriculum, starter project, tests, check-in template, and calendar included. No setup script is required.

## A beginner-friendly AWS study project

This is a guided 90-day practice plan for learning how cloud applications work. You will build one small Notes API and improve it a little at a time. You do not need to understand every AWS term before you start.

The basic pattern is simple:

1. Learn one small idea.
2. Try it on your computer.
3. Check that it works.
4. Write down what you learned.

The detailed course files are underneath this page. You can use them one session at a time.

The default language for curriculum, Exercode materials, activities, and check-ins is English.

The plan starts with Python, Linux, networking, and Git. It then moves through Docker, AWS services, Terraform, CI/CD, observability, security, and system design.

## Start here

If this is your first visit, use these links in order:

| Step | File or folder | Purpose |
|---:|---|---|
| 1 | [`curriculum/activities/README.md`](curriculum/activities/README.md) | Read how one study session works |
| 2 | [`curriculum/activities/M00-account-safety.md`](curriculum/activities/M00-account-safety.md) | Begin with computer and AWS account safety |
| 3 | [`curriculum/curriculum.md`](curriculum/curriculum.md) | See the full 13-week plan |
| 4 | [`notes/check-ins/TEMPLATE.md`](notes/check-ins/TEMPLATE.md) | Copy this file for your daily check-in |
| 5 | [`curriculum/exercode/README.md`](curriculum/exercode/README.md) | Learn what the optional interactive lessons are |
| 6 | [`calendar/aws-road-to-cloud-engineering-101.ics`](calendar/aws-road-to-cloud-engineering-101.ics) | Use the prepared study schedule |
| 7 | [`verification/verify_challenge.py`](verification/verify_challenge.py) | See an example of an automatic check |
| 8 | [`projects/reliable-notes-api/`](projects/reliable-notes-api/) | Run the working Notes API project |
| 9 | [`notes/`](notes/) | Keep your daily notes here |

You only need the first two links for your first session.

## What you are building

Build and explain a Notes API that can be:

- run locally;
- packaged with Docker;
- deployed with infrastructure as code;
- monitored and tested;
- secured with least-privilege access; and
- restored after a simple failure.

The practice application is a small Notes API. An API is a program that receives a request and sends back a response. You will first run it on your computer, then make it look more like a cloud application.

Floci is the preferred local AWS emulator where it supports the service being studied. It lets you practice without immediately creating paid AWS resources. Use a real AWS account only with billing alerts, cleanup steps, and a clear spending limit.

## What the words mean

| Word | Plain meaning |
|---|---|
| Cloud engineering | Building and operating applications on computers reached through the internet |
| AWS | Amazon's collection of cloud services |
| API | A set of requests and responses that lets programs talk to each other |
| Container | A packaged way to run an application with the files it needs |
| Terraform | Text files that describe cloud resources so they can be created consistently |
| Floci | A local tool for practicing some AWS-style tasks without using the real AWS service |
| Activity | One guided practice task |
| Assessment | A check that shows what you can do |
| Exercode | An optional interactive lesson and coding-exercise format; it is not AWS |

## What one study session looks like

For a normal session, open the activity file for the current module and work through these parts:

| Part | Your job |
|---|---|
| Understand | Read the short explanation and say what you expect to happen |
| Try | Follow the smallest example or write the first version yourself |
| Check | Run the provided test or verification script |
| Explain | Describe what happened in your own words |
| Record | Copy [`notes/check-ins/TEMPLATE.md`](notes/check-ins/TEMPLATE.md), fill it in, and commit it |

If you get stuck, use the next hint in the activity. A hint is part of the learning process. It is not a failure.

## 13-week outline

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

## How the folders fit together

The project separates curriculum design from course delivery:

| Directory | Purpose |
|---|---|
| [`curriculum/learning-objectives/`](curriculum/learning-objectives/) | Individual, clickable learning objectives and evidence |
| [`curriculum/content-and-subjects/`](curriculum/content-and-subjects/) | Concepts, services, and technical subjects |
| [`curriculum/teaching-methods/`](curriculum/teaching-methods/) | Scaffolded learning cycle and tutoring methods |
| [`curriculum/assessments/`](curriculum/assessments/) | Rubrics, weekly records, and final assessment |
| [`curriculum/activities/`](curriculum/activities/) | Detailed Diagnose, Scaffold, Practice, and Transfer activities |
| [`curriculum/ontology/`](curriculum/ontology/) | The formal map connecting goals, topics, activities, and evidence |
| [`curriculum/scaffolding/`](curriculum/scaffolding/) | What help to use when you are stuck |
| [`curriculum/exercode/`](curriculum/exercode/) | Optional interactive lessons and auto-checked coding problems |
| [`curriculum/gaps-and-improvements.md`](curriculum/gaps-and-improvements.md) | Coverage review and additions based on expert guidance |
| [`projects/reliable-notes-api/`](projects/reliable-notes-api/) | The runnable application used for hands-on work |
| [`scripts/`](scripts/) | Calendar, learner-workspace, and link-checking tools |
| [Learner GitHub template](https://github.com/JustineDevs/Cloud-Engineering-101-Learner-Template) | Create a separate learner repository with GitHub's **Use this template** button |

You do not need to open every folder at once. The activity file is the normal starting point. The other folders explain or support the activity when you need them.

Each activity tells you what to know first, what to do, what to save, and how to check it. A smaller AI model can help with simple definitions and hints. A larger model is reserved for repeated confusion, architecture, security, cost, and final review. Read [the model-help guide](curriculum/scaffolding/README.md) when you begin using AI.

## Daily study loop

Each weekday session takes about 90 minutes. Saturday is an integration session of about two hours. Sunday is a shorter review session.

1. Remember yesterday's idea without looking at your notes.
2. Study one small concept.
3. Build or change one small part of the project.
4. Run the check.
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

## Using AI safely

Use AI in stages. During the first month, ask for definitions, questions, and feedback on your explanations. Later, ask for hints, test cases, Terraform review, security review, and incident simulations. Read every suggested change. Do not paste credentials or secrets into an AI tool. Keep your final decisions in your own notes. Follow the [model-help guide](curriculum/scaffolding/README.md) before switching from a smaller to a larger model.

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

## What an AWS cloud internship can look like

If you are studying cloud computing and wondering what to expect from an AWS internship—whether at AWS directly or at a company running on AWS—this is a practical view of the work. The exact role varies by team, but these are common responsibilities and learning activities.

### Core responsibilities

- **Cloud automation and scripting:** Write Python or Bash scripts and use AWS Lambda to automate routine infrastructure tasks and resource cleanups.
- **Infrastructure as code:** Assist with building and deploying cloud resources using AWS CloudFormation or Terraform.
- **Monitoring and troubleshooting:** Set up CloudWatch dashboards and alerts, then help senior engineers investigate logs and system issues.
- **Cost and security optimization:** Review IAM policies for least-privilege access and identify idle resources to help control cloud spending.

### A typical daily routine

- **Morning standup:** Align with your team and mentor on daily targets, tasks, and blockers.
- **Hands-on development:** Build assigned features, write code, improve automation, or work on an intern capstone project.
- **Study and certification time:** Learn consistently and prepare for certifications such as the AWS Certified Solutions Architect–Associate.
- **Mentorship and code reviews:** Pair with cloud engineers to review pull requests, troubleshoot incidents, and discuss architecture designs.

### Essential skills to get started

- A working understanding of core AWS services such as **EC2, S3, IAM, VPC, and Lambda**.
- Hands-on practice with the Linux command line and Git version control.
- A problem-solving mindset, clear written communication, and a willingness to ask questions.

Use the detailed [AWS cloud internship and interview guide](curriculum/career/aws-cloud-internship-interview-guide.md) to practise the reported interview topics, networking layers, Linux troubleshooting, AWS service explanations, and behavioral STAR stories.

## When you are finished

The project is complete when you can build it from a clean checkout, explain its request and identity paths, show automated checks, recover from a seeded failure, explain its cost and security choices, and reproduce the setup from code.

Keep the work in small commits. A daily check-in commit can be as simple as `study: complete module 01 activity`. Record decisions and unfinished items in [`notes/`](notes/).

## Continue after this challenge

When you finish this 90-day challenge, continue with AWS's official learning and certification path. The challenge gives you practical foundations; the next step is structured exam preparation and certification.

<table>
  <tr>
    <td><strong>1. Learn</strong></td>
    <td><a href="https://aws.amazon.com/training/learn-about/cloud-practitioner/">AWS Cloud Practitioner learning path</a></td>
    <td>Build foundational AWS knowledge and prepare for the entry-level certification.</td>
  </tr>
  <tr>
    <td><strong>2. Certify</strong></td>
    <td>
      <a href="https://aws.amazon.com/certification/certified-cloud-practitioner/">AWS Certified Cloud Practitioner</a><br>
      <a href="https://aws.amazon.com/certification/certified-cloud-practitioner/"><img src="https://d1.awsstatic.com/onedam/marketing-channels/website/aws/en_US/certification/approved/images/certification-badges/clf-badge-resized.af6428258905cc1838aa186fb6c543c3a026694c.png" alt="AWS Certified Cloud Practitioner badge" width="96"></a>
    </td>
    <td>Validate your understanding of AWS cloud concepts, services, security, billing, and support.</td>
  </tr>
  <tr>
    <td><strong>3. Extend</strong></td>
    <td>
      <a href="https://aws.amazon.com/certification/certified-ai-practitioner/">AWS Certified AI Practitioner</a><br>
      <a href="https://aws.amazon.com/certification/certified-ai-practitioner/"><img src="https://d1.awsstatic.com/onedam/marketing-channels/website/aws/en_US/certification/approved/images/certification-badges/aif-badge-resized.cdc2da1ba5c67a42174066a8783f07de9b103537.png" alt="AWS Certified AI Practitioner badge" width="96"></a>
    </td>
    <td>Build on your cloud foundation with responsible AI, generative AI, and machine-learning concepts.</td>
  </tr>
  <tr>
    <td><strong>4. Apply</strong></td>
    <td><a href="https://www.linkedin.com/help/linkedin/answer/a507663">Add your certification badge to LinkedIn</a></td>
    <td>Use the <a href="https://atoz.amazon/en-us/jobs/teams/amazon-web-services/internships#jobs-search">official AWS jobs and internships search</a> to find cloud roles that match your projects, skills, and experience.</td>
  </tr>
</table>

The badge helps show verified learning on your profile. When applying, also include your working project, GitHub repository, practical evidence, and a short explanation of what you built and operated.
