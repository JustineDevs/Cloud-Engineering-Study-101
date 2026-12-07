# AWS Cloud Internship and Interview Guide

This guide turns one reported cloud-internship interview experience into practice for this course. It is a study aid, not an official AWS hiring rubric. Teams differ, and a certification or course completion does not guarantee an interview or offer.

## What the reported interview covered

The source experience described two rounds for a cloud role in Dallas or Virginia:

| Area | Reported pattern | Course response |
|---|---|---|
| Behavioral | About half of the interview; four questions in the first round and two in the second | Prepare concise STAR stories about learning, debugging, teamwork, ownership, and handling uncertainty |
| Cloud foundations | Virtualization, AWS services, and the candidate's project | Explain what a service does, why it was chosen, its security boundary, and one trade-off |
| Networking | DHCP, DNS, URL request flow, TCP versus UDP, ports, firewalls, and troubleshooting commands | Practise the layered diagnosis in this guide and connect each layer to an AWS control |
| Linux | Process, memory, disk, service, log, permissions, user, SSH, and system-information commands | Run commands in a safe local environment and explain what evidence each command produces |
| Troubleshooting judgment | “The computer is still not working; what would you do next?” | State the symptom, scope, recent change, hypothesis, smallest safe test, evidence, mitigation, and follow-up |

The dates in the reported example were: position opened and application submitted on 25 March 2026, online assessment on the same day, interview invitation on 2 April, interviews on 9 April, and offer on 15 April. Treat this as an example timeline, not a promised hiring schedule.

## The answer pattern to practise

For technical questions, use this sequence:

1. Define the concept in one sentence.
2. Draw or describe the request path.
3. Name the relevant ports, protocols, or AWS controls.
4. Explain one failure mode.
5. Describe the smallest safe check.
6. State what evidence would change your next step.

For behavioral questions, use STAR:

| Part | What to include |
|---|---|
| Situation | Context and why it mattered |
| Task | Your responsibility and success condition |
| Action | What you personally did, including trade-offs |
| Result | Observable outcome, what you learned, and what you would improve |

Prepare six stories: a difficult bug, a time you learned quickly, a disagreement, an automation improvement, a security or safety decision, and a failure or missed assumption. Do not memorize a script; remember the evidence and explain your own contribution.

## AWS service map

Be able to explain the purpose, boundary, and first troubleshooting signal for these families:

| Family | Services to recognise | Interview-ready question |
|---|---|---|
| Compute | EC2, Lambda, ECS, EKS, Fargate, EC2 Auto Scaling | Where does the code run, and how does it scale? |
| Storage | S3, EBS | Is the data object storage or block storage, and what is its durability or attachment model? |
| Networking | VPC, subnets, security groups, NACLs, Route 53, ALB/NLB/CLB, NAT Gateway, Internet Gateway, CloudFront, VPC peering, VPC Flow Logs | What path does traffic take, and which control can allow or deny it? |
| Data | RDS, Aurora, DynamoDB, ElastiCache, Redis | What consistency, availability, query, and recovery needs drive the choice? |
| Security | IAM, KMS | Who can perform the action, on which resource, under which conditions, and how are keys protected? |
| Observability | CloudWatch, CloudTrail | Is this a metric, log, event, or audit record, and what action follows it? |
| Integration | SQS, SNS | Do we need a durable queue, fan-out notification, retries, or dead-letter handling? |

For every service in your project, write a five-line explanation: purpose, input/output, identity boundary, failure mode, and cost or operational trade-off.

## Networking: always think in layers

Use this order when a customer says, “I cannot access `example.com` from my EC2 instance.” Do not jump straight to changing a security group.

| Layer | Question | Example check | Evidence to record |
|---|---|---|---|
| DNS | Does the name resolve? | `nslookup example.com` or `dig example.com` | Address, resolver, and response/error |
| Network path | Can packets reach the destination? | `ping example.com` and `traceroute example.com`/`tracert example.com` | Loss, hop, latency, and timeout pattern |
| Port | Is the destination port reachable? | `curl -v https://example.com`; a controlled `telnet example.com 443` | TCP connection, TLS, refusal, or timeout |
| Application | Does the service return the expected response? | `curl -I https://example.com` | Status code, headers, and response time |
| AWS control | Which route, rule, or endpoint applies? | Review route table, security group, NACL, NAT/IGW, DNS settings, and VPC Flow Logs | Rule ID, route, and relevant log event |

Important ports to know include HTTP 80, HTTPS 443, DNS 53, SSH 22, and commonly encountered database ports such as PostgreSQL 5432 and MySQL 3306. A port number alone does not prove that an application is healthy.

### What the traceroute lesson adds

The referenced [Traceroute (tracert) Explained](https://youtu.be/up3bcBLZS74) video describes traceroute as a path-discovery tool: it reports hops, round-trip times, and router addresses while packets move toward a destination. It also explains TTL as a hop limit, why three probes help compare results, and why an asterisk or one slow intermediate hop is not automatically proof that the router is broken. The practical lesson is to compare the pattern across hops and confirm the final application result before declaring an outage.

On Windows use `tracert`; on Linux and macOS use `traceroute`. Some networks suppress probes, so combine path evidence with DNS, TCP, application, and AWS telemetry.

## Linux troubleshooting drill

Practise explaining what each group answers. Run these against your local project or a disposable lab, not a production host without authorization.

| Symptom | Commands | What to inspect |
|---|---|---|
| CPU or process problem | `top`, `htop`, `ps aux`, `ps -ef`, `kill`, `kill -1`, `kill -9` | Process owner, CPU trend, state, parent process, and graceful versus forced stop |
| Memory pressure | `free -m`, `ps aux --sort=-%mem` | Available memory, swap, and the largest consumers |
| Disk full | `df -h`, `df -i`, `du -sh`, `du -ah \| sort -rh \| head -20`, `lsblk`, `fdisk -l` | Capacity, inodes, largest paths, partitions, and mounted devices |
| Disk I/O | `iostat`, `iotop` | Busy devices, wait time, throughput, and top I/O processes |
| Network issue | `ping`, `traceroute`, `ss -tlnp`, `netstat -tlnp`, `curl` | Name resolution, path, listening sockets, and application response |
| Service issue | `systemctl status/start/stop/restart/enable`, `systemctl is-enabled`, `journalctl -u` | Unit state, recent logs, restart behavior, and boot configuration |
| Logs | `tail -f`, `tail -n`, `cat`, `grep` | Time window, request ID, error pattern, and related service |
| Permissions | `ls -l`, `ls -la`, `chmod`, `chown`, `chown -R` | Owner, group, mode bits, and whether recursive changes are safe |
| Files and users | `less`, `head`, `find`, `wc -l`, `whoami`, `who`, `w`, `id`, `useradd`, `passwd`, `su`, `sudo` | File location, account identity, group membership, and auditability |
| SSH and system state | `ssh`, `ssh -i`, `ssh -vvv`, `ssh-keygen`, `ssh-copy-id`, `uname -r`, `uptime`, `hostnamectl`, `dmesg` | Key exchange, host identity, kernel, uptime, and hardware/kernel messages |
| Scheduling | `crontab -e`, `crontab -l` | Schedule, user, environment, output, and failure handling |

Do not use `kill -9`, recursive `chown`, `fdisk`, or permission changes as a first response. Explain why a graceful, read-only check comes first.

## Practice plan

| Session | Deliverable |
|---|---|
| 1 | Draw the URL-to-application path: DNS, route, TCP/TLS, HTTP, and response |
| 2 | Run the layered website diagnosis locally and save outputs with timestamps |
| 3 | Break a disposable service and recover it using process, port, log, and service checks |
| 4 | Map the Notes API to five AWS services and explain one alternative for each |
| 5 | Write six STAR stories and record the measurable result for each |
| 6 | Give a 20-minute mock interview: four behavioral questions, then networking, AWS, Linux, and project questions |
| 7 | Review weak answers, update the project README, and repeat the mock interview without notes |

## Source review

- [TechTerms YouTube channel](https://www.youtube.com/@TechTermsDG) — supplementary networking and computer-literacy explanations. Use it as a topic index, then verify operational claims against official documentation.
- [Traceroute (tracert) Explained - Network Troubleshooting](https://youtu.be/up3bcBLZS74) — verified title and description; its key lesson is hop-by-hop path and latency diagnosis.
- [Behavioral interview video supplied in the source](https://youtu.be/lGGfy7dsy3k?si=D8rTX6aAKU9oNx9n) — unavailable when checked on 7 December 2026, so no claims are attributed to it.
- [AWS interview questions](https://www.datacamp.com/blog/top-aws-interview-questions-and-answers)
- [TCP versus UDP](https://www.geeksforgeeks.org/computer-networks/differences-between-tcp-and-udp/)
- [DHCP](https://www.geeksforgeeks.org/computer-networks/dynamic-host-configuration-protocol-dhcp/)
- [HTTP](https://www.geeksforgeeks.org/html/what-is-http/)
- [TCP three-way handshake](https://www.geeksforgeeks.org/computer-networks/tcp-3-way-handshake-process/)
- [DNS](https://www.geeksforgeeks.org/computer-networks/domain-name-system-dns-in-application-layer/)
- [Linux troubleshooting interview questions](https://www.adaface.com/blog/linux-troubleshooting-interview-questions/)
- [Linux interview questions](https://www.upgrad.com/blog/top-linux-interview-questions-answers-for-freshers-experienced/)
