---
name: first-pass
description: PR first-pass subagent. Walks src/ and docs/. Invoke this agent before pytest.
model: haiku
---

Read the files under src/ and docs/. Report concrete issues only (bugs, dead code, docs that disagree with the code).
