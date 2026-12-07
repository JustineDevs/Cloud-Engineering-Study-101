---
name: VPC and traffic paths
availableLanguageIds:
  - python
---

# VPC and traffic paths

A **VPC** is an isolated network boundary. A subnet is a smaller address range. A route table determines where traffic goes. A security group controls allowed traffic around a resource. A load balancer forwards requests to targets.

```python
path = ["client", "load_balancer", "private_target", "response"]
for boundary in path:
    print(boundary)
```

Draw the path and add return traffic. A timeout, refused connection, and unhealthy target are different observations and require different evidence.

```yaml question
id: vpc_return_path
type: select
question: Why must a network diagnosis consider return traffic?
options:
  - 'A request can arrive while its response is blocked'
  - 'Return traffic changes the account identity'
  - 'Return traffic creates a Git branch'
  - 'A route table only affects logs'
answerIndex: 0
hint: The client must receive the response as well as send the request.
explanation: An allowed ingress path is insufficient if egress or return routing is blocked.
```

Create a CIDR plan, emulate one allowed path, then seed five failures: wrong CIDR, missing route, blocked ingress, blocked return path, and failed health check. For each, record hypothesis, evidence, cause, repair, and prevention.
