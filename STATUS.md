# Repository status

Paper: Prior Diffusiveness and Regret in the Linear-Gaussian Bandit
Authors: Yifan Zhu, John C. Duchi, and Benjamin Van Roy
Primary source: arXiv:2601.02022v2
Collection label: ICML 2026

Former GitHub repository: https://github.com/MachineLearning-Nerd/icml26-repro-GeYKOC4BzB-prior-diffusiveness-and-regret-in-the-linear-gaussian-bandit
Target GitHub repository: https://github.com/MachineLearning-Nerd/icml26-prior-diffusiveness-linear-gaussian-bandit
Canonical branch: main

Current phase: published_and_verified
Publication status: normalized repository published and remote branch cleanup verified; audit dossier added; no new scientific run was started
Compute policy: historical evidence used HF cpu-upgrade with 8 cgroup-confirmed CPUs and no accelerator; no new expensive run is authorized by this cleanup

Source pin:

- arXiv v2 source SHA-256: 8c7ea48b9aec7f923ee9f6e32fbf40a8fda705b20007b6e90b06ba050765507a
- canonical cumulative run: 9f5f4163-9715-45c8-acc5-d019631e4dac
- pre-normalization scientific commit: dc846a196fbe617be155d4a1cd8025e41fa43622

Claim status:

- Claim 1: VERIFIED source-exact proof-dependency reconstruction and continuous-ball audit
- Claim 2: VERIFIED exact additive trace identity and controls
- Claim 3: FALSIFIED as registered; the complete paper lemma contains an omitted positive trace correction
- Claim 4: VERIFIED universal lower-bound reconstruction and independent policy audit
- Claim 5: VERIFIED strong-log-concavity reconstruction and non-Gaussian audit

The current main branch contains the latest publication surface. Fourteen historical experiment branch pointers are documented in branch-audit.md and were retired after the audit was committed.

Audit records:

- CLAIM_EVIDENCE.md records how each claim is produced and what evidence supports it.
- SOURCE_AUDIT.md records paper and implementation provenance.
- BRANCH_AUDIT.md records the canonical main branch and all fourteen retired orx branches.
- ENVIRONMENT.md records the fixed environment and historical run provenance.
- REPORT.md records the final scope and limitations.
- CITATION.cff and AUTHOR_THANK_YOU.md provide citation and author attribution.
- verify_final.py checks the dossier, evidence hashes, branch state, and canonical commit identity.
