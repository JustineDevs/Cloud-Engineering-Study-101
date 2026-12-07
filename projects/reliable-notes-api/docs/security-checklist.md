# Security practice checklist

The starter API is local-only and intentionally incomplete. Use this checklist to turn security topics into evidence during M04 and M11.

| Control | Question | Evidence |
|---|---|---|
| Access control | Can one user read another user's note? | Denied test or design note |
| Input validation | What happens with empty, oversized, or unexpected fields? | Automated test |
| Secrets | Are credentials absent from source and logs? | Secret scan and review |
| Dependencies | Are dependencies pinned and reviewed? | Dependency report |
| Network | Is the service exposed only where intended? | Binding and firewall record |
| Encryption | Where is data encrypted in transit and at rest? | Local limitation or AWS setting |
| Logging | Can a request be traced without logging sensitive data? | Sample log review |
| Alerting | Does a security event produce an actionable signal? | Alert or simulated response |
| Supply chain | Can you identify the source of the image and packages? | Artifact/provenance record |
| Error handling | Do errors avoid exposing internals? | Invalid-input and failure tests |

For each control, record the environment, the exact check, the result, and the remaining limitation. A configuration setting alone is not proof that a control works.
