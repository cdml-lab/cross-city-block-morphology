# Thirteen-city type examples (manuscript revision)

Pooled combined classification of the thirteen-city set (K = 14; `type` = computational cluster id 0–13, as in
`assignments.csv`; `type_code` = publication code U1–U14, mapped in `results/type_numbering.csv`), computed from the
released labels, the morphometric descriptors and the image-component shares (no external variable). Units are
street enclosures, building patches or analytical partitions (`origin`). Block keys as in
`results/thirteen_cities/assignments.csv`.

- `type_city_profiles.csv` - one row per type and city where the type has units (168 rows, in type order): `units`,
  `share_of_city` (share of the city's units), `normalised_mass` (the type's share of the city's units divided by
  the sum of these shares over the thirteen cities), `present` (normalised mass >= 0.5/13), `origins` (units by
  origin) and the medians of `height_m` (footprint-weighted mean building height), `gsi`, `fsi`,
  `mean_footprint_m2`, `buildings_per_ha`, `shared_walls`, `street_edge` and `block_area_ha` (unit area).
- `type_summary.csv` - per type (in type order): `present_cities` (number) and `cities`, `continents`,
  `city_specific` (>= 50 % of
  the normalised mass in one city), `top_city`, `top_mass`, `units`, and the range of city medians relative to the
  range of type medians.
- `examples.csv` - the units shown in Figure 10 (`role`, `type`, `type_code`, `city`, `block_key`, `block_id`,
  `origin`) with
  their own values (columns as above) and image-component shares `share_c0`-`share_c4` (component names by city:
  `results/supplementary_archive/representations/image_component_names.csv`). Chosen by fixed rules: (R1) the type
  present in most cities, in one present city per continent; (R2) among the other types present in >= 4 cities, the
  one most different from R1, in every city where it is present; (R3) the two city-specific types closest in median
  height and coverage; (R4) the other city-specific types, each in its main city. Each unit is the one nearest its
  type's median profile of the eight key descriptors and the five image-component shares (median/IQR standardised,
  the two groups weighted equally, as in the combined representation).
