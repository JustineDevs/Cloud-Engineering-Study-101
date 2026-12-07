# Module 01: Linux, networking, Git, and HTTP

**Objective:** Explain and inspect a request from a client to a local process.

| Stage | Activity | Evidence | Adaptive route |
|---|---|---|---|
| Diagnose | Trace `http://localhost` from browser/client to process and name DNS, TCP, HTTP, port, and process roles. | Request-flow sketch and five retrieval answers | Below 60%: use a six-box template. Above 85%: add a timeout and refused-connection branch. |
| Scaffold | Run a health endpoint and inspect files, processes, ports, logs, and Git history. | Command sheet with observed output | Stuck: use one command per boundary and predict output before running it. Ready early: change the port and diagnose the failure. |
| Practice | Build the Python health endpoint and an automated terminal check. | Source, verification script, passing output | Failure path: recover from a missing file, wrong port, or bad working directory. |
| Transfer | Explain the same path using AWS-shaped terms: DNS, load balancer, target, security group, and application process. | Annotated diagram and oral explanation | Extension: compare localhost with a public endpoint. |

**Tutor questions:** Where does the request first become bytes? Which component owns the port? What observation distinguishes a refused connection from a timeout?

## Detailed execution guide

### Activity 1 — Diagnose: predict the request path (20 minutes)

**Scenario:** A user opens the Notes API health URL. You must predict every boundary before running it.

1. Draw `client -> DNS/name resolution -> TCP connection -> port -> HTTP request -> process -> response`.
2. Label where a name becomes an address, where a connection is accepted, and where application code runs.
3. Add two failure branches: refused connection and timeout.
4. Write one observation that distinguishes each branch.

**Expected result:** Your explanation includes process, socket/port, protocol, status code, and response body. You do not treat DNS, TCP, and HTTP as the same layer.

**Scaffold:** Start with six boxes. Then add the failure branch. A smaller model may ask one retrieval question at a time; a larger model is reserved for conflicting diagnoses.

**Verification:** Explain the diagram in two minutes and score at least 4/5 retrieval answers.

### Activity 2 — Scaffold: inspect a working endpoint (35 minutes)

**Starting state:** A small Python health endpoint or the project starter code is available locally.

1. Locate the entrypoint, dependency file, and response code.
2. Start the service and record the process ID, listening port, and command used.
3. Call the endpoint with a browser or terminal client and record status, headers, and body.
4. Inspect the process, port, file, and recent log entries using separate commands.
5. Commit only the diagnostic notes, not generated output.

**Expected observation:** The process owns the listening socket; the client does not. The status code and body are application evidence, while the port/process commands are operating-system evidence.

**Failure recovery:** Change the port once. Predict the failure, observe it, restore the original setting, and rerun the check.

**Verification:** A new learner can reproduce the start, request, inspection, and stop sequence from your notes.

### Activity 3 — Practice: build and verify the health endpoint (50 minutes)

Implement a `/health` endpoint with a stable response shape and a terminal verification script.

**Constraints:** It must return a success status when healthy, use an explicit port, fail clearly when the port is unavailable, and have no hidden external dependency.

1. Write the expected input/output contract before coding.
2. Implement the smallest endpoint.
3. Add a test for the success path and one malformed/configuration path.
4. Run the verifier from the project directory and from a clean shell.
5. Record the exact command and output.

**Pass condition:** The verifier fails when the endpoint is absent and passes when it is correct.

**Extension:** Add a request ID and structured log entry, then explain why it helps operations.

### Activity 4 — Transfer: map local to cloud (25 minutes)

Annotate the local diagram with AWS-shaped replacements: Route 53/DNS, load balancer, security group, target, application process, and logging destination. For every replacement, write what new failure or cost it introduces.

**Adaptive decision:** If you confuse boundaries, repeat Activity 2 with one boundary at a time. If the verifier and explanation pass, move to M02. If finished early, diagnose a timeout versus refused connection without looking at notes.
