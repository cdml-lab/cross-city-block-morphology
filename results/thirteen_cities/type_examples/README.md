# Thirteen-city type examples

Pooled combined classification of the thirteen-city set (K = 14; `type` = computational cluster id 0–13, as in
`assignments.csv`; `type_code` = publication code U1–U14, mapped in `results/type_numbering.csv`), computed from the
released labels, the morphometric descriptors and the image-component shares (no external variable). Units are
street enclosures, building patches or analytical partitions (`origin`). Block keys as in
`results/thirteen_cities/assignments.csv`.

- `type_city_profiles.csv` - one row per type and city where the type has units (168 rows, in type order): `units`,
  `share_of_city` (share of the city's units), `normalised_mass` (the type's share of the city's units divided by
  the sum of these shares over the thirteen cities), `present` (normalised mass >= 0.5/13), `origins` (units by
  origin) and the medians of `height_m` (footprint-weighted mean building height), `gsi`, `fsi`,
  `mean_footprint_m2`, `buildings_per_ha`, `shared_walls`, `street_edge` and `block_area_ha` (unit area). Table S5
  of the supplement prints the rows of the types in `examples.csv` where `present` is true.
- `type_summary.csv` - per type (in type order): `present_cities` (number) and `cities`, `continents`,
  `city_specific` (true for a city-concentrated type: >= 50 % of the normalised mass in one city; the column keeps
  its original name), `top_city`, `top_mass`, `units`, and the range of city medians relative to the range of type
  medians.
- `examples.csv` - the units shown in Figure 10 (`role`, `type`, `type_code`, `city`, `block_key`, `block_id`,
  `origin`) with their own values (columns as above) and image-component shares `share_c0`-`share_c4` (component
  names by city: `results/supplementary_archive/representations/image_component_names.csv`), in the order of the
  figure. Chosen by fixed rules (no unit replaced by hand):
  - types (`role` = the morphological family, the ordering group of `results/type_numbering.csv`): in each family
    (perimeter; fine/medium-grain; large-footprint/high-rise; open/superblock), the type present in the most
    cities, ties broken by the number of units (U1, U7, U9, U13); in addition U10, the only high-rise type
    ("towers"), as a second row of its family (`role` ending in "high-rise");
  - cities: up to four per type: the city with the largest normalised mass on each continent where the type is
    present, in decreasing normalised mass; types present on fewer than four continents are completed with their
    other present cities in decreasing normalised mass (Mumbai for U7, Montreal for U10);
  - unit: the unit of the type in that city nearest the type's median profile in that city, in the eight key
    descriptors (height, GSI, FSI, mean footprint, building density, shared walls, street-edge share, unit area)
    and the five image-component shares (median/IQR standardised, the two groups weighted equally, as in the
    combined representation).
  Earlier example selections are in the repository history.
- `examples_figure_s4.csv` - the units shown in Supplementary Figure S4: the nine types that Figure 10 does not
  show (U2, U3, U4, U5, U6, U8, U11, U12, U14), chosen with the same city and unit rules, in the order of the
  figure (`role` = the ordering group; columns as `examples.csv`). A type present in fewer than four cities is shown
  in its present cities only (U3, U6 and U8: three each), so the file has 33 rows.
