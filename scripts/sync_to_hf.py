#!/usr/bin/env python3
"""Mirror a dataset release of this repo to the Hugging Face dataset.

Runs in .github/workflows/sync-hf.yml on every published dataset release
(tag v*.*.*). Uploads the exported tables (``data/<config>/``), ``RELEASE.md``
and ``manifest.json`` to the HF dataset repo, and sets the HF dataset card
(README.md) to the generated ``RELEASE.md``, which carries the YAML
frontmatter (license, tags, per-table configs) and no internal source
references. The curated SEO README lives in this repo's GitHub README.

Environment variables:
    HF_TOKEN          Hugging Face token with write access to the dataset
                      (repo secret of this repo). Required.
    HF_DATASET_REPO   HF dataset repo id. Default: homoplantus/plantascore-data.
    RELEASE_TAG       The dataset release tag (e.g. v1.1.0). Defaults to "dev".
"""

import os
import sys
from pathlib import Path

DEFAULT_HF_REPO = "homoplantus/plantascore-data"

UPLOAD_PATTERNS = ("data/", "RELEASE.md", "manifest.json")


def require_env(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise SystemExit(f"ERROR: {name} is not set.")
    return value


def main() -> None:
    hf_token = require_env("HF_TOKEN")
    repo_id = os.environ.get("HF_DATASET_REPO", DEFAULT_HF_REPO)
    release_tag = os.environ.get("RELEASE_TAG", "dev")
    root = Path(__file__).resolve().parent.parent

    from huggingface_hub import HfApi

    api = HfApi(token=hf_token)
    api.create_repo(repo_id=repo_id, repo_type="dataset", exist_ok=True)

    files = sorted(
        p for p in root.rglob("*")
        if p.is_file() and any(str(p.relative_to(root)).startswith(pat) for pat in UPLOAD_PATTERNS)
    )
    if not files:
        raise SystemExit(f"ERROR: no dataset files found under {root} (data/, RELEASE.md, manifest.json).")

    for path in files:
        rel = path.relative_to(root)
        api.upload_file(
            path_or_fileobj=str(path),
            path_in_repo=str(rel),
            repo_id=repo_id,
            repo_type="dataset",
            commit_message=f"Sync dataset {release_tag} from github.com/homoplantus/plantascore-data: {rel}",
        )
        print(f"Uploaded {rel} to hf.co/datasets/{repo_id}")

    # The HF card IS the generated RELEASE.md (it carries the YAML frontmatter
    # and no internal source references); the curated SEO README lives on GitHub.
    card = (root / "RELEASE.md").read_text(encoding="utf-8")
    api.upload_file(
        path_or_fileobj=card.encode("utf-8"),
        path_in_repo="README.md",
        repo_id=repo_id,
        repo_type="dataset",
        commit_message=f"Sync dataset {release_tag}: refresh card from RELEASE.md",
    )
    print(f"Updated README.md card from RELEASE.md on hf.co/datasets/{repo_id}")
    print(f"HF sync complete for dataset release {release_tag}.")


if __name__ == "__main__":
    sys.exit(main())
