# Commands

Project orientation and evidence used `orx projects --json`, `orx runs 6fccf7be-7945-4f95-a1be-770a144af5bc`, `orx exp status <id>`, `orx exp desc <id>`, and `orx logs <run-id>`.

Every scientific run used:

```bash
orx exp run <experiment-id> --flavor cpu-upgrade --image ghcr.io/astral-sh/uv:python3.12-bookworm-slim
```

The inherited command on every node was:

```bash
uv sync --frozen --no-dev && uv run --frozen --no-sync python reproduce.py
```

No GPU backend, local research process, conda environment, unmanaged pip invocation, alternate run command, or environment-prefixed scientific knob was used.
