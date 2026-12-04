#!/usr/bin/env python3
"""Mirror a dataset release of this repo to the Hugging Face dataset.

Runs in .github/workflows/sync-hf.yml on every published dataset release
(tag v*.*.*). Uploads the exported tables (``data/<config>/``), ``RELEASE.md``
and ``manifest.json`` to the HF dataset repo, and makes sure the HF dataset
card (README.md) has YAML frontmatter — prepending the standard block if the
card is missing it, injecting only the ``configs`` stanza if it already has
frontmatter without configs. The curated card body is never replaced.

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

CARD_FRONTMATTER = """---
license: cc-by-4.0
language:
  - en
tags:
  - plants
  - gardening
  - plant-care
  - open-data
  - dataset
pretty_name: Plantascore public dataset
configs:
  - config_name: species
    data_files:
      - split: train
        path: data/species/*.parquet
  - config_name: field_values
    data_files:
      - split: train
        path: data/field_values/*.parquet
---
"""

UPLOAD_PATTERNS = ("data/", "RELEASE.md", "manifest.json")


def require_env(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise SystemExit(f"ERROR: {name} is not set.")
    return value


def ensure_frontmatter(text: str) -> str:
    """Guarantee YAML frontmatter (license + configs) without losing the body."""
    stripped = text.lstrip()
    if not stripped.startswith("---"):
        return CARD_FRONTMATTER + "\n" + stripped
    end = stripped.index("\n---", 3)
    block = stripped[:end]
    if "configs:" in block:
        return text
    configs_stanza = "\n".join(
        line for line in CARD_FRONTMATTER.splitlines()
        if line.startswith("configs:")
        or line.startswith("  - config_name:")
        or line.startswith("    data_files:")
        or line.startswith("      - split:")
        or line.startswith("        path:")
    )
    return "---\n" + configs_stanza + block[3:] + stripped[end:]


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

    try:
        local = api.hf_hub_download(repo_id=repo_id, filename="README.md", repo_type="dataset")
        existing = Path(local).read_text(encoding="utf-8")
    except Exception:
        existing = None
    card = (root / "RELEASE.md").read_text(encoding="utf-8") if existing is None else ensure_frontmatter(existing)
    api.upload_file(
        path_or_fileobj=card.encode("utf-8"),
        path_in_repo="README.md",
        repo_id=repo_id,
        repo_type="dataset",
        commit_message=f"Sync dataset {release_tag}: ensure card YAML frontmatter",
    )
    print(f"Ensured README.md card (with YAML frontmatter) on hf.co/datasets/{repo_id}")
    print(f"HF sync complete for dataset release {release_tag}.")


if __name__ == "__main__":
    sys.exit(main())
