# Plantascore Data

Open plant species dataset from HomoPlantus' Plantascore index — an initiative by [HomoPlantus](https://homoplantus.com).

It contains curated, structured records for common houseplants and garden plants: scientific and common names (English/French aliases), light and water needs, soil, size and habit, human/pet safety levels, and the **Plantascore rating (A–E)** with its underlying adaptability, safety and ease-of-care scores.

The data is factual and community-maintained — contributions welcome via PR.

- **Live product & docs:** [homoplantus.com](https://homoplantus.com)
- **Initiative page:** [plantascore.com](https://plantascore.com)
- **License:** [CC BY 4.0](LICENSE) — free to use and share, with attribution
- **Cite as:** [![DOI](https://zenodo.org/badge/github/1482124701.svg)](https://doi.org/10.5281/zenodo.24850623) — metadata in `CITATION.cff`; each release has its own version DOI on Zenodo

## Contents

| File | Description |
|---|---|
| `data/species/public_plantascore_species.parquet` / `.csv` | One row per species: names, care attributes, safety levels, scores |
| `data/field_values/public_plantascore_field_values.parquet` / `.csv` | Allowed values for every score input field (the contribution contract) |
| `RELEASE.md` | Dataset card for the latest release (version, content hash, row counts) |
| `manifest.json` | Machine-readable manifest: dataset version, content hash, per-table row counts and checksums |
| `LICENSE` | CC BY 4.0 legal code |

## Quick start

Python:

    import pandas as pd
    df = pd.read_parquet("data/species/public_plantascore_species.parquet")
    df[df["water_need"] == "low_water_needs"].head()

Or on Hugging Face:

    from datasets import load_dataset
    ds = load_dataset("homoplantus/plantascore-data", "species")

## Contributing

Found a missing species or a wrong value? Open an issue or send a PR — please keep one row per species and stable IDs. Dataset releases are versioned (`v1.0.0`, …); see `RELEASE.md` and the Releases page.

## License

Data: [CC BY 4.0](LICENSE). Export script: MIT. If you reuse the dataset, please attribute "Plantascore, an initiative by HomoPlantus".

## Latest release

- Dataset version: `v1.2.0` (data changed vs previous publish), source release (plantdata_sql): `v1.5.0` — see `RELEASE.md` for row counts and generation time.
