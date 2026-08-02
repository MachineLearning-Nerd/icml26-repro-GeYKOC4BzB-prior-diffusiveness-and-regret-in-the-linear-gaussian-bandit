# Method, fixed command, and provenance

## Fixed command

```bash
uv sync --frozen --no-dev && uv run --frozen --no-sync python reproduce.py
```

Every experiment node inherited this command verbatim. Scientific variants are committed code, never environment-prefixed knobs.

## Locked environment

- Python `==3.12.*`
- `uv.lock` committed
- NumPy `2.5.1`
- SymPy `1.14.0`
- marimo `0.23.16`
- One repository-level `.venv`; no conda or unmanaged pip

Downloads: [`pyproject.toml`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/pyproject.toml), [`uv.lock`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/uv.lock), [`all source files`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/tree/main/source).

## Source and run provenance

- Paper: arXiv `2601.02022v2`
- Source URL: `https://export.arxiv.org/e-print/2601.02022v2`
- Retrieved with explicit browser User-Agent on `2026-08-02`
- Source SHA-256: `8c7ea48b9aec7f923ee9f6e32fbf40a8fda705b20007b6e90b06ba050765507a`
- HTML SHA-256: `b50c0fb047a6cb6caef759af6bf30c111ca055c7a7c7a29e856df89dbf2b5d15`
- Baseline parent: `b520eb78a12fd448cb070486d791552b8c25fdcc`
- Winning scientific Git SHA: `dc846a196fbe617be155d4a1cd8025e41fa43622`
- Cumulative run: `9f5f4163-9715-45c8-acc5-d019631e4dac`
- Master seed: `20260802`; per-cell seeds are emitted in raw results

## Compute and runtime

Before each run we estimated 8 cores and selected Hugging Face `cpu-upgrade`. The job reported a cgroup CPU quota of `8.0`, 64 host-visible/affinity CPUs, Python `3.12.12`, and `nvidia-smi present=false`. The flavor documents 8 vCPU, 32 GB RAM, no accelerator. The cumulative run took `4m14s` wall time and `229.543s` inside the scientific verifier.

## Failure semantics

`reproduce.py` exits nonzero if any evidence gate fails. Each independent checker also exits nonzero on invalid evidence. Controls are run as subprocesses and the cumulative verifier requires their nonzero exits: truncated Claim 3, indefinite covariance, missing sphere, clairvoyant policy, and Laplace strong-log-concavity admission.

Raw run metadata and controls: [`run-metadata.json`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/evidence/run-metadata.json), [`checker-output.json`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/evidence/checker-output.json), [`commands.md`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/evidence/commands.md).
