# Claim 3 — literal registered inequality

**Current result: FALSIFIED.** The registration omits Lemma 3's positive trace correction. With `d=T=12`, `V0=10^-6 I`, `p=1`, and one update along each coordinate, all assumptions hold but the potential is `12,000,000` while the registered right side is `331.572277` (`36,191×` violation). The complete paper right side is `18,000,313.572` on the same witness.

- Fixed command: `uv sync --frozen --no-dev && uv run --frozen --no-sync python reproduce.py`
- HF run: `de0024fb-2880-4f46-a731-79d95904e9a7`
- Git SHA: `be99d9f5e677a2d5453b2502d008bf87e8742f8a`
- Raw JSON: `../../../.openresearch/artifacts/claim-3/raw_output.json`
- Verifier: `../../../reproduce.py`
- Independent checker and failing control: `../../../independent_checker.py`

The current result supersedes the old aggregate `Verification run`, which is retained later as **Historical rejected baseline**.

