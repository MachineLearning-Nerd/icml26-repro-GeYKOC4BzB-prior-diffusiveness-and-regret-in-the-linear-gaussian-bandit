# Source audit

## Paper identity

| Field | Record |
| --- | --- |
| Title | Prior Diffusiveness and Regret in the Linear-Gaussian Bandit |
| Authors | Yifan Zhu; John C. Duchi; Benjamin Van Roy |
| Primary source | https://arxiv.org/abs/2601.02022 |
| Pinned revision | arXiv 2601.02022v2 |
| Public review record | https://openreview.net/forum?id=GeYKOC4BzB |
| Collection label | ICML 2026 |
| Paper DOI | https://doi.org/10.48550/arXiv.2601.02022 |

The collection label is an organizing label for this repository set; it does
not change the paper's arXiv or review metadata.

## Source pins

- arXiv source archive:
  https://export.arxiv.org/e-print/2601.02022v2
- Source archive SHA-256:
  8c7ea48b9aec7f923ee9f6e32fbf40a8fda705b20007b6e90b06ba050765507a
- ar5iv HTML:
  https://ar5iv.labs.arxiv.org/html/2601.02022
- ar5iv HTML SHA-256:
  b50c0fb047a6cb6caef759af6bf30c111ca055c7a7c7a29e856df89dbf2b5d15
- Source retrieval record: 2026-08-02, recorded by the original campaign.

The claim contracts preserve the relevant source anchors:
analysis.tex:1-42 for Claim 1, analysis.tex:44-68 for Claim 2,
analysis.tex:166-185 for Claim 3, lower-bounds.tex and
proof-lower-bound.tex for Claim 4, and log-concave.tex plus
proof-log-concave.tex for Claim 5.

## Implementation provenance

No author-maintained code repository was identified in the public paper
record used by this audit. The Python code in this repository is an
independent reconstruction. The historical evaluator surface under
candidate/hf is a presentation of this repository's recorded evidence, not
an assertion that it is author code.

## Evidence boundaries

- Symbolic certificates reconstruct proof dependencies and algebraic
  identities; they are not formal proof-assistant artifacts.
- Finite simulation, policy, and grid results corroborate declared cases only.
- Claim 3 is a counterexample to the literal registered predicate. The
  complete paper Lemma 3, including its positive trace correction, is kept
  separate.
- The historical run and release checks are provenance. The cleanup did not
  authorize or start a new expensive scientific run.
- A current judge score is not inferred from the stored score forecast.
