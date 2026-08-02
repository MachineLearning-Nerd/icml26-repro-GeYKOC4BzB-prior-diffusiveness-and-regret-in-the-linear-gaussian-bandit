# Evaluator-blind pre-publication review

The review used only a fresh copy of the judged Space plus the candidate text allowlist. Repository-only knowledge, OpenResearch logs, and unpublished branches were excluded.

## First pass — missing evidence treated as missing

Files opened, in order: `README.md`, `logbook.json`, `pages/current/page.md`, the five current claim pages, `pages/method/page.md`, `pages/visibility/page.md`, and `pages/release/page.md`.

The reviewer located the current verifier and all five verdicts, but could not resolve three promised release artifacts: `pages/report/page.md`, `evidence/upload-allowlist.json`, and `evidence/upload-manifest.sha256`. They existed only as planned routes or links. This pass therefore rejected release readiness.

## Fixes

The illustrated report and its four SVGs were added to the exact upload mapping. A text-only allowlist and SHA-256 manifest were added. The release verifier now checks every mapped local file, remote-path uniqueness, text extensions, manifest hashes, the historical overwrite set, claim-page contents, routes, controls, and credential-like patterns. `marimo check` is part of the cumulative fixed command.

## Second pass — repeated after fixes

The same traversal was repeated from `README.md` and `logbook.json` in a fresh overlaid candidate. Files opened: `pages/current/page.md`; `pages/claim-1/page.md` through `pages/claim-5/page.md`; `pages/method/page.md`; `pages/report/page.md` and its four images; `pages/visibility/page.md`; `pages/release/page.md`; every linked raw evidence file; every linked checker/source file; `evidence/upload-allowlist.json`; and both manifests.

The reviewer found the exact source quantifiers, assumptions, numerical audits, executable source, fixed command and lock, raw inline results and downloadable files, independent checker results, negative controls, limitations, Git SHA, seeds, CPU allocation, runtime, and current verdict on every claim. The current verifier is first in navigation; historical pages are explicitly labeled `Historical rejected baseline`. No missing visibility-matrix cell remained.
