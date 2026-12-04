# Plantascore public dataset

- Release tag: `v1.4.3`
- Generated at (UTC): 2026-12-04T15:54:20+00:00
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

## Latest release

- Dataset version: `1781dd983ba7` (data changed vs previous publish), source release (plantdata_sql): `v1.4.4` — see `RELEASE.md` for row counts and generation time.
