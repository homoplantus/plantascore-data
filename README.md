# Plantascore Data

Open plant species dataset from HomoPlantus' Plantascore index — an initiative by [HomoPlantus](https://homoplantus.com).

It contains curated, structured records for common houseplants and garden plants: scientific and common names (English/French aliases), light and water needs, soil, size and habit, human/pet safety levels, and the **Plantascore rating (A–E)** with its underlying adaptability, safety and ease-of-care scores.

The data is factual and community-maintained — contributions welcome via PR.

- **Live product & docs:** [homoplantus.com](https://homoplantus.com)
- **Initiative page:** [plantascore.com](https://plantascore.com)
- **License:** [ODbL 1.0](LICENSE) — free to use and share, with attribution and share-alike
- **Cite as:** see `CITATION.cff` (archived with a DOI on Zenodo)

## Contents

| File | Description |
|---|---|
| `data/species.parquet` / `data/species.csv` | One row per species: names, care attributes, safety levels, scores |
| `data/aliases.csv` | Common names per species, per language (en, fr, la) |
| `data/care_labels.csv` | Human-readable EN/FR labels for all enum values |
| `SCHEMA.md` | Data dictionary: every column, type and meaning |
| `scripts/export-plantascore-dataset.ts` | Script that regenerates the dataset from the source database |
| `CITATION.cff` | Citation metadata (also archived on Zenodo with a DOI) |
| `CHANGELOG.md` | Version history |

## Quick start

Python:

    import pandas as pd
    df = pd.read_parquet("data/species.parquet")
    df[df["water_need"] == "low_water_needs"].head()

Or on Hugging Face:

    from datasets import load_dataset
    ds = load_dataset("homoplantus/plantascore-species")

## Contributing

Found a missing species or a wrong value? Open an issue or send a PR against `data/species.csv` — please keep one row per species and stable IDs. Releases are versioned (`v1.0.0`, …); see `CHANGELOG.md`.

## License

Data: [ODbL 1.0](LICENSE). Export script: MIT. If you reuse the dataset, please attribute "Plantascore, an initiative by HomoPlantus" and share derivatives under the same license.

## Latest release

- Tag: `v1.4.0` (see `RELEASE.md` for row counts and generation time; data files: `public_plantascore_species.csv/.parquet`, `public_plantascore_field_values.csv/.parquet`)
