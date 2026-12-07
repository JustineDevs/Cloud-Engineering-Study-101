---
name: Docker and reproducible execution
availableLanguageIds:
  - python
---

# Docker and reproducible execution

An **image** packages application inputs. A **container** is a running instance of an image. A port mapping connects a host port to a container port. Runtime configuration should not be hidden inside the image.

```python
import os

port = os.environ.get("PORT", "8000")
print(f"configured port: {port}")
```

Run this example with and without `PORT` and explain which value is supplied at runtime.

```yaml question
id: docker_runtime
type: select
question: Which value is normally supplied at runtime rather than baked into an image?
options:
  - 'A deployment-specific port'
  - 'The application source file'
  - 'The dependency lockfile'
  - 'The image build instruction'
answerIndex: 0
hint: Runtime configuration varies by environment.
explanation: A deployment-specific port can be supplied as an environment value or mapping.
```

Build the health endpoint image, run it with an explicit port, inspect logs and metadata, and run the smoke test from a clean checkout. Diagnose wrong port, missing environment, stale image, and wrong working directory as separate failures.

```yaml question
id: docker_reproducible
type: select
question: What best demonstrates reproducibility?
options:
  - 'A clean checkout can build and pass the same smoke test'
  - "The image works once on the author's machine"
  - 'The image has a long tag'
  - 'The container was never stopped'
answerIndex: 0
hint: Reproducibility requires a repeatable starting state.
explanation: A clean checkout removes undocumented host state from the claim.
```
