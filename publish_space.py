#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

from huggingface_hub import CommitOperationAdd, HfApi


ROOT = Path(__file__).parent


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--expected-parent", required=True)
    args = parser.parse_args()
    allowlist = json.loads((ROOT / "candidate/hf/evidence/upload-allowlist.json").read_text())
    operations = [
        CommitOperationAdd(path_in_repo=item["remote"], path_or_fileobj=(ROOT / item["local"]).read_bytes())
        for item in allowlist["files"]
    ]
    result = HfApi().create_commit(
        repo_id=allowlist["space_id"],
        repo_type="space",
        revision="main",
        parent_commit=args.expected_parent,
        operations=operations,
        commit_message="Publish claim-by-claim reproduction evidence",
    )
    print(json.dumps({"space_id": allowlist["space_id"], "revision": result.oid}, sort_keys=True))


if __name__ == "__main__":
    main()
