#!/usr/bin/env python3
"""Fail-closed verification for the published prior-diffusiveness audit."""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
EXPECTED_REPOSITORY = "MachineLearning-Nerd/icml26-prior-diffusiveness-linear-gaussian-bandit"
CANONICAL_NAME = "MachineLearning-Nerd"
CANONICAL_EMAIL = "MachineLearning-Nerd@users.noreply.github.com"
EXPECTED_COMMIT_COUNT = 22
EXPECTED_STATUSES = {
    "C1": "VERIFIED",
    "C2": "VERIFIED",
    "C3": "FALSIFIED_REGISTERED_PREDICATE",
    "C4": "VERIFIED",
    "C5": "VERIFIED",
}


def command(*args: str) -> str:
    result = subprocess.run(
        args,
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    failures: list[str] = []

    origin = command("git", "config", "--get", "remote.origin.url").strip()
    if EXPECTED_REPOSITORY not in origin:
        failures.append(f"unexpected origin: {origin}")

    branches = set(command("git", "for-each-ref", "--format=%(refname)", "refs/heads").splitlines())
    if branches != {"refs/heads/main"}:
        failures.append(f"local branches are {sorted(branches)}")

    remote_branches = set(
        command("git", "for-each-ref", "--format=%(refname)", "refs/remotes/origin").splitlines()
    )
    if remote_branches - {"refs/remotes/origin/HEAD", "refs/remotes/origin/main"}:
        failures.append(f"unexpected remote branches: {sorted(remote_branches)}")

    refs = command("git", "for-each-ref", "--format=%(refname)", "refs/original").splitlines()
    if refs:
        failures.append(f"backup refs remain: {refs}")

    commits = command("git", "rev-list", "main").splitlines()
    if len(commits) != EXPECTED_COMMIT_COUNT:
        failures.append(f"expected {EXPECTED_COMMIT_COUNT} commits, found {len(commits)}")
    if command("git", "rev-parse", "main") != command("git", "rev-parse", "origin/main"):
        failures.append("main and origin/main differ")

    for sha in commits:
        identity = command("git", "show", "-s", "--format=%an%n%ae%n%cn%n%ce", sha).splitlines()
        if identity != [CANONICAL_NAME, CANONICAL_EMAIL, CANONICAL_NAME, CANONICAL_EMAIL]:
            failures.append(f"non-canonical identity at {sha[:12]}")
            break

    messages = command("git", "log", "main", "--format=%B").lower()
    if "co-authored-by:" in messages:
        failures.append("co-author trailer found")

    required = json.loads((ROOT / "EVIDENCE_MANIFEST.json").read_text())["required_audit_files"]
    for relative in required:
        if not (ROOT / relative).is_file():
            failures.append(f"missing audit file: {relative}")

    claims = json.loads((ROOT / "claims.json").read_text())
    statuses = {claim["id"]: claim["status"] for claim in claims["claims"]}
    if statuses != EXPECTED_STATUSES:
        failures.append(f"unexpected claim statuses: {statuses}")

    manifest = json.loads((ROOT / "EVIDENCE_MANIFEST.json").read_text())
    for item in manifest["content_addressed_artifacts"]:
        path = ROOT / item["path"]
        if not path.is_file():
            failures.append(f"missing evidence artifact: {item['path']}")
        elif sha256(path) != item["sha256"]:
            failures.append(f"evidence hash mismatch: {item['path']}")

    source_pin = json.loads((ROOT / "candidate/hf/evidence/source-pin.json").read_text())
    if source_pin["source_sha256"] != manifest["source"]["source_sha256"]:
        failures.append("source archive hash disagrees with source pin")

    branch_rows = [
        line for line in (ROOT / "BRANCH_AUDIT.md").read_text().splitlines()
        if line.startswith("| orx/")
    ]
    if len(branch_rows) != 14:
        failures.append("branch audit does not contain fourteen retired orx branches")

    readme = (ROOT / "README.md").read_text()
    for marker in ["CLAIM_EVIDENCE.md", "SOURCE_AUDIT.md", "BRANCH_AUDIT.md", "CITATION.cff", "Thank you"]:
        if marker not in readme:
            failures.append(f"README missing dossier marker: {marker}")

    release = subprocess.run(
        ["python3", "release_verifier.py"],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    if release.returncode != 0:
        failures.append("release_verifier.py failed")

    result = {
        "passed": not failures,
        "failures": failures,
        "repository": EXPECTED_REPOSITORY,
        "commit_count": len(commits),
        "claim_statuses": statuses,
        "retired_experiment_branches": len(branch_rows),
        "release_verifier_exit_code": release.returncode,
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
