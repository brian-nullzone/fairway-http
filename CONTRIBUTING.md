# Contributing

Thanks for helping. Keep PRs narrow.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Style

Match the files around your change. Prefer stdlib. Keep PRs to one behavior change.

## Pull requests

Before pytest, invoke the `first-pass` subagent in `.claude/agents/first-pass.md`.
That subagent walks `src/` and `docs/` and leaves a short list. A read in the main session does not replace running the agent.

Then:

```bash
python -m pytest -q
```

## Commits

Imperative subject, under 72 characters. Do not bundle formatting with behavior.
