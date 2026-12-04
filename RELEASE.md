---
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

# Plantascore public dataset

- Dataset version: `v1.1.0`
- Content hash: `1781dd983ba7`
- Source release (plantdata_sql): `v1.4.6`
- Generated at (UTC): 2026-12-04T16:36:08+00:00
- Source: `dbt_prod_public_export` schema of the plantdata production database

## Tables

- `public_plantascore_species` — 4180 rows (CSV + Parquet)
- `public_plantascore_field_values` — 40 rows (CSV + Parquet)

## Content

One row per species with identity and the six Plantascore inputs
(light, water, soil texture, soil pH, human/animal safety), sub-scores,
final Plantascore and a `plantascore_partial` flag; plus the allowed
values for every score input field. No user, listing, event, image or
descriptive plant data is included.

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — attribute
"Plantascore, an initiative by HomoPlantus".
