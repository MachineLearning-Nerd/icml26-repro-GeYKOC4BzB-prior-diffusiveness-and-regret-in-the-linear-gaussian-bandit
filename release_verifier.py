#!/usr/bin/env python3
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).parent
ALLOWED_SUFFIXES = {".csv", ".json", ".lock", ".md", ".py", ".sha256", ".svg", ".toml"}
CLAIM_STATUS = {"1": "VERIFIED", "2": "VERIFIED", "3": "FALSIFIED", "4": "VERIFIED", "5": "VERIFIED"}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_manifest(path: Path) -> dict[str, str]:
    result = {}
    for line in path.read_text().splitlines():
        digest, name = line.split(maxsplit=1)
        result[name.strip()] = digest
    return result


def main() -> None:
    failures: list[str] = []
    candidate = ROOT / "candidate/hf"
    logbook = json.loads((candidate / "logbook.json").read_text())
    verdict = json.loads((candidate / "evidence/final-verdict.json").read_text())
    allowlist = json.loads((candidate / "evidence/upload-allowlist.json").read_text())
    upload_manifest = load_manifest(candidate / "evidence/upload-manifest.sha256")
    historical = load_manifest(candidate / "evidence/historical-manifest.sha256")

    children = {item["slug"]: item for item in logbook["root"]["children"]}
    if logbook["root"]["slug"] != "current":
        failures.append("canonical root is not current")
    for claim, expected in CLAIM_STATUS.items():
        slug = f"claim-{claim}"
        page_path = candidate / children[slug]["file"]
        page = page_path.read_text()
        required = [
            f"Verdict: {expected}",
            "Exact claim",
            "assumption",
            "Independent",
            "Negative control",
            "Raw ",
            "Fixed command",
            "Limitations and deviations",
        ]
        missing = [token for token in required if token.lower() not in page.lower()]
        if missing:
            failures.append(f"{slug} missing {missing}")
    if verdict["claims"] != CLAIM_STATUS or not verdict["all_scientific_gates_pass"]:
        failures.append("final verdict JSON does not match accepted scientific result")

    with (candidate / "evidence/visibility-matrix.csv").open(newline="") as handle:
        matrix = list(csv.DictReader(handle))
    if len(matrix) != 5 or any("no" in {value.lower() for value in row.values()} for row in matrix):
        failures.append("visibility matrix has a missing claim or negative cell")

    entries = allowlist["files"]
    remotes = [entry["remote"] for entry in entries]
    if len(remotes) != len(set(remotes)):
        failures.append("upload allowlist contains duplicate remote paths")
    for entry in entries:
        local = ROOT / entry["local"]
        remote = entry["remote"]
        if not local.is_file():
            failures.append(f"missing allowlisted file: {entry['local']}")
            continue
        if Path(remote).suffix not in ALLOWED_SUFFIXES:
            failures.append(f"non-text extension in allowlist: {remote}")
        if remote != "evidence/upload-manifest.sha256":
            expected = upload_manifest.get(remote)
            if expected != sha256(local):
                failures.append(f"manifest mismatch: {remote}")

    old_paths = set(historical)
    overwritten = old_paths.intersection(remotes)
    if overwritten != {"README.md", "logbook.json"}:
        failures.append(f"unexpected historical overwrite set: {sorted(overwritten)}")
    historical_titles = [item["title"] for item in logbook["root"]["children"] if item["file"] in old_paths]
    if not historical_titles or any(not title.startswith("Historical rejected baseline") for title in historical_titles):
        failures.append("historical pages are not explicitly labeled")

    report = (ROOT / "reports/prior-diffusiveness/report.md").read_text()
    for image in re.findall(r"!\[[^]]*\]\((images/[^)]+)\)", report):
        if not (ROOT / "reports/prior-diffusiveness" / image).is_file():
            failures.append(f"report image missing: {image}")
    canonical = (candidate / "pages/current/page.md").read_text()
    for route in ["claim-1", "claim-2", "claim-3", "claim-4", "claim-5", "method", "report", "visibility", "release"]:
        if f"#/{route}" not in canonical:
            failures.append(f"canonical page does not expose route {route}")

    scanned = "\n".join((ROOT / entry["local"]).read_text(errors="replace") for entry in entries)
    secret_patterns = [r"hf_[A-Za-z0-9]{20,}", r"AKIA[0-9A-Z]{16}", r"-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY-----"]
    if any(re.search(pattern, scanned) for pattern in secret_patterns):
        failures.append("credential-like material found in upload allowlist")

    result = {
        "passed": not failures,
        "failures": failures,
        "claim_status": CLAIM_STATUS,
        "allowlisted_text_files": len(entries),
        "historical_files_recorded": len(historical),
        "historical_overwrites": sorted(overwritten),
        "canonical_root": logbook["root"]["file"],
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
