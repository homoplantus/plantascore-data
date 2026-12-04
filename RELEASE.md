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
---

# Plantascore public dataset

- Dataset version: `1781dd983ba7` (content hash of the CSV exports)
- Source release (plantdata_sql): `v1.4.4`
- Generated at (UTC): 2026-12-04T16:06:17+00:00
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
