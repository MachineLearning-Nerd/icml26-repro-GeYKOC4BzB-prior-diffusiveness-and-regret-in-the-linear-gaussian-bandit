# Environment and artifact record

## Fixed scientific command

~~~text
uv sync --frozen --no-dev && uv run --frozen --no-sync python reproduce.py
~~~

The cleanup did not start a new scientific run. The results below are the
historical cumulative campaign that produced the committed evidence.

## Canonical cumulative run

| Field | Value |
| --- | --- |
| Run ID | 9f5f4163-9715-45c8-acc5-d019631e4dac |
| Source experiment SHA | dc846a196fbe617be155d4a1cd8025e41fa43622 |
| Backend | Hugging Face cpu-upgrade |
| CPUs | 8 estimated; 8 cgroup quota |
| Documented memory | 32 GB |
| Accelerator | none |
| Python | 3.12.12 |
| Locked NumPy | 2.5.1 |
| Locked SymPy | 1.14.0 |
| Locked Marimo | 0.23.16 |
| Master seed | 20260802 |
| Scientific runtime | 229.5429586549999 seconds |
| Recorded wall runtime | 4m14s |

## Source and evidence hashes

| Path | SHA-256 |
| --- | --- |
| candidate/hf/evidence/final-verdict.json | c14e49bce9247a9e1c26a2c186e7782bc916d1f934c4b208d8df498c6c4e955e |
| candidate/hf/evidence/claim-1-summary.json | 88575de7c8bc6a8521a795a24c9668e853ff67130fe7a7159ec73840d57bae85 |
| candidate/hf/evidence/claim-2-sweep.csv | d4fe34fd391a5598969015d1dbe587f723424f83d77c7062f85ea6794bba2e35 |
| candidate/hf/evidence/claim-3-witness.json | 86e2c65c6b3628c32bb9248d2f1e4bd85e6ea99a656073f5ee757dc9822216e5 |
| candidate/hf/evidence/claim-4-summary.json | 6714993f98c301efdce8ab6a1bb16fe716e65edb0551381e0326fdd2e30484f6 |
| candidate/hf/evidence/claim-5-grid.csv | 7012bf181cc0926432cf47efacb0227d608eb24d92b8b0a9b0d9d77e181b79a1 |
| candidate/hf/evidence/run-metadata.json | 85447d8cb3a1805ce264ddcc67f8759ead7b5eb60b70c91dd5b9d0d0d59d566b |
| candidate/hf/evidence/source-pin.json | a9bb13550ea040698c48e332ee90db0a7e882aa0d160ddbea23ef58bd63829fb |
| candidate/hf/logbook.json | 99a49049970fcd347121d16fd85c1670baa4d1df6183477ce879a29a84e4e0b9 |

The complete evaluator upload manifest is candidate/hf/evidence/upload-manifest.sha256.

## Reproduction boundary

Dependencies are pinned by pyproject.toml and uv.lock. The recorded run used
the fixed command above and no GPU. A future rerun must create a new run
record and must not silently overwrite these content-addressed results.
