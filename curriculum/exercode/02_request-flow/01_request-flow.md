---
name: Request flow and shell evidence
availableLanguageIds:
  - python
---

# Request flow and shell evidence

A request crosses boundaries: client, name resolution, TCP connection, port, HTTP request, process, and response. A **port** identifies a process endpoint. A **status code** describes the application response.

```python
request = {"method": "GET", "path": "/health"}
response = {"status": 200, "body": "ok"}
print(request["method"], request["path"])
print(response["status"], response["body"])
```

Run it, then draw the same flow for `localhost`. Change the port in your local service and observe the difference between a refused connection and a timeout.

```yaml question
id: request_port
type: select
question: Which component owns the listening port in a local HTTP service?
options:
  - 'The server process'
  - 'The browser tab'
  - 'The response body'
  - 'The Git commit'
answerIndex: 0
hint: The process accepts connections on the port.
explanation: The server process binds and listens on the port.
```

Create a health endpoint and inspect its process, port, files, and logs. Record the command, predicted output, observed output, and what the observation proves. Commit the diagnostic note, not generated logs.

```yaml question
id: request_failure
type: select
question: What is the strongest first action when a health check fails?
options:
  - 'Inspect the boundary that should have changed and compare it with evidence'
  - 'Grant every permission'
  - 'Delete the entire environment'
  - 'Change several settings at once'
answerIndex: 0
hint: Isolate one boundary before changing another.
explanation: Evidence-led isolation prevents symptom and cause from being confused.
```
