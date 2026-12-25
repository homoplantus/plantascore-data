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

- Dataset version: `v1.3.0`
- Content hash: `e09f53fdf2ed`
- Generated at (UTC): 2026-12-25T22:54:34+00:00

## Tables

- `public_plantascore_species` — 4200 rows (CSV + Parquet)
- `public_plantascore_field_values` — 41 rows (CSV + Parquet)

## Content

One row per species with identity and the six Plantascore inputs
(light, water, soil texture, soil pH, human/animal safety), sub-scores,
final Plantascore and a `plantascore_partial` flag; plus the allowed
values for every score input field. No user, listing, event, image or
descriptive plant data is included.

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — attribute
"Plantascore, an initiative by HomoPlantus".
