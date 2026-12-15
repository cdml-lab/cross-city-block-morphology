# Extended results archive (supplementary material)

Numerical outputs and documentation of the extended results archive cited by the supplementary material of the manuscript
"Measuring and Learning Urban Form: A Cross-City Comparison of Morphometric and Self-Supervised Representations". All
files are aggregate statistics of the published models or documentation; no figures, imagery, image features,
block-level construction years or land-use records are included (those layers are available from the providers cited
in the article). Values are given at the precision of the study outputs; the article rounds them. They are archived
numerical results: they were computed after fitting with the study's analysis scripts, which are not part of the
repository, and its code does not recompute them (repository README, *What is reproducible and what is archived*).

Paths are relative to this folder (`results/supplementary_archive/`) unless stated otherwise.

## Index

| Item | File | Content |
|---|---|---|
| Morphometric descriptor dictionary (manuscript Section 3.2) | `representations/morphometric_descriptor_dictionary.csv` | the 46 descriptors of representation A: group, name, definition, unit and aggregation |
| Dimensionality rule, every candidate and criterion | `model_selection/dimensionality_rule_diagnostics.csv` | every candidate d of the pooled models of both samples against d = 2: silhouette-gap gain, stability, K repeatability, missing-height screening (E1), exclusions, criteria, adopted d |
| Fusion-weight sensitivity, by rule and at K = 10 | `robustness/fusion_weight_sensitivity.csv` | morphometric variance share 0.3–0.7: K by rule and K = 10, agreement with the adopted classification (ARI) and with A and B (AMI), type–city Cramér's V, construction-year η²H |
| Imagery-source sensitivity | `robustness/imagery_source_sensitivity.csv` | Manhattan and Amsterdam re-embedded from the Tel Aviv-Yafo imagery provider: selected K, agreement with the adopted partitions (pooled model and individual-city models), type–city Cramér's V, construction-year and mixing-entropy η²H |
| Image-window coverage by city | `image_support/spatial_support.csv` | share of blocks at least 99 % inside the 154 m and 169 m windows and share of each window inside the block, by city |
| η² of descriptor groups, pooled models (Figure 6) | `representations/descriptor_group_eta2_pooled.csv` | mean η² of the descriptors of each group under the pooled A, B and C classifications (the values of Figure 6); group members: `representations/descriptor_group_mapping.csv` |
| Pooled type profiles, complete (Supplementary Table S2) | `type_profiles/pooled_type_profiles_three_cities.csv` | the 28 pooled types of A, B and C: code, name, blocks in total and by city, medians of block area, GSI, FSI, height, mean footprint, buildings, shared walls, street edge and the five image-component shares (Table S2 shows a subset) |
| City-normalised composition of the pooled types, reference sample (Section 4.4) | `type_profiles/city_normalised_composition_three_cities.csv` | for every pooled type of A, B and C: code, name, blocks in total and by city, the city-normalised shares (the type's share of each city's blocks divided by the sum of these shares over the three cities) and the recurrence class of Supplementary Section S2 (common, shared or city-concentrated, with the cities concerned) |
| Matched-K assessment, including mixing entropy and modal land use | `external_assessment/matched_k_all_measures.csv` | pooled models refitted at K = 8, 10, 12: construction-year η²H, mixing-entropy η²H and modal-use Cramér's V over all blocks, construction-year and mixing-entropy η²H within each city (composition R²: `landuse_composition_r2_points.csv`) |
| Effect sizes with 95% CIs by model and scope (Figure 7 and Supplementary Table S3) | `external_assessment/effect_sizes_by_scope.csv` | spatial CIs: city models at their adopted K (construction-year η²H and composition R²); pooled models within each city at K = 10, A also at its adopted K = 8 (construction-year η²H; composition: `landuse_composition_r2_bootstrap.csv`); paired construction-year differences within each city at K = 10 (C−A, C−B, B−A) |
| Paired bootstrap comparisons (spatial resampling) | `external_assessment/paired_bootstrap_eta2_all.csv` | pooled models over all blocks: construction-year and mixing-entropy η²H of each representation at K = 10 (A also at K = 8) with spatial CIs, and paired differences at K = 10 (C−A, C−B, B−A) |
| Land-use composition R²: values, bootstrap, implementation check | `external_assessment/landuse_composition_r2_points.csv`, `landuse_composition_r2_bootstrap.csv`, `verification/landuse_permanova_check.csv` (from the repository root) | composition R² of the pooled models at K = 8, 10, 12, over all blocks and within each city; spatial CIs of each representation at K = 10 (A also at K = 8) and of the paired differences at K = 10; the R² of the study code, the distance form and principal-coordinate space |
| Dispersion (PERMDISP) by scope and type | `external_assessment/landuse_dispersion_permdisp.csv`, `landuse_dispersion_by_type.csv` | PERMDISP at K = 10: F, permutation p and distances to the type centroids, over all blocks and within each city |
| Land-use mixing entropy (effect sizes) | `external_assessment/landuse_mixing_entropy_effect_sizes.csv` | mixing-entropy η²H of the city models and the pooled models at their adopted K (pooled models within each city and at K = 8, 10, 12: `matched_k_all_measures.csv`) |
| Tel Aviv-Yafo A3, the dominant morphometric type (Figure 8, Supplementary Section S3): profiles, distributions, separation of every measure, year effect sizes, representatives | `tel_aviv_dominant_morphometric_type/` | A3 by image type: profiles, the numbers of Figure 8 (`subgroup_distributions.csv`), cross-tabulation, separation of the four principal image subgroups (median and maximum η² and every measure), construction-year effect sizes including the exploratory comparison with coordinate groups (Section S3), representative blocks |
| Thirteen-city type profiles and examples | `results/thirteen_cities/type_examples/` (from the repository root) | pooled combined types by city, type summary, the units of Figure 10 and Supplementary Figure S4 (selection rules in its `README.md`) |
| Assignments, models (selection and stability diagnostics) and types of both samples | `results/three_cities/`, `results/thirteen_cities/` (from the repository root) | every block's types; every model (`models.csv`: d, K, rule status, silhouette, gap above the noise baseline, stability median and interquartile range, K repeatability); every type (`docs/results.md`) |
| Type numbering: computational identifiers and publication codes | `results/type_numbering.csv` (from the repository root) | for every pooled type of both samples: computational cluster id (as in `assignments.csv`), publication number and code, name, colour and ordering group |

Further documentation in this folder:

| File | Content |
|---|---|
| `representations/image_measure_dictionary.csv` | the 23 image-component measures of representation B: group, name, definition, unit |
| `representations/image_component_names.csv` | the name given to each image component (c0–c4) in each city of both samples |
| `representations/descriptor_group_mapping.csv` | the group of each morphometric descriptor and image measure in the dictionaries and in the descriptor-group η² values of Figure 6 |
| `type_profiles/representative_blocks_three_cities.csv` | the blocks shown for the pooled types in Figure 4 (combined) and Figure S2 (morphometric and image) |

## Conventions

- `track`: representation A (morphometric), B (image, self-supervised) or C (combined). Adopted pooled three-city
  models: A K = 8, B K = 10, C K = 10 (d = 5, 5, 8); city models: `results/three_cities/models.csv`.
- Types: `type` (and `B_type`) is the computational cluster id, as in `results/<set>/assignments.csv`; `code`,
  `type_code` and `B_code` are the publication codes of the article (A1–A8, B1–B10, C1–C10; thirteen-city
  combined U1–U14), numbered in a morphological sequence and mapped to the ids in `results/type_numbering.csv`.
- `model`: `pooled` or the city whose model it is; `scope`: the blocks over which a value is computed, `pooled` (all
  blocks of the three cities) or a city (TLV Tel Aviv-Yafo, MAN Manhattan, AMS Amsterdam). A `_<city>` suffix marks
  a pooled model assessed within that city.
- `K`: number of types; `adopted`: K is the representation's adopted K (matched-K comparisons refit the pooled models
  at K = 8, 10 and 12).
- `contrast`: a representation (A, B, C) or a paired difference (C-A, C-B, B-A: first minus second).
- Statistics (column names, or values of `statistic`): `year_eta2H`, construction year, Kruskal-Wallis
  η²H = (H − k + 1)/(n − k); `landuse_composition_r2`, PERMANOVA R² on squared Bray-Curtis distances between the
  seven footprint-weighted use shares (primary land-use measure); `landuse_entropy_eta2H`, η²H of the Shannon entropy
  of the seven use shares (secondary); `landuse_modal_v`, Cramér's V of type and modal use class (secondary). `eta2`:
  η² = between-type / total sum of squares of a standardised measure.
- Intervals (`ci_low`, `ci_high`): 95 % percentile intervals of 1,000 paired resamples of 500 m grid cells within each
  city (spatial bootstrap); `share_positive`: share of resamples with a positive difference.
- `n`: blocks entering a value (dated blocks for construction year, blocks with land-use records for land use);
  `blocks`: blocks of a type, subgroup or city.
- Block keys `<city>-<block_id>` as in `results/<set>/assignments.csv`; image components by id (c0–c4).
- Blank cells: not applicable.

## Columns

### model_selection/dimensionality_rule_diagnostics.csv
One row per candidate d > 2 of the pooled models (`set`: `three_cities`, `thirteen_cities`), compared with d = 2 on
the same data (rule and outcomes: `docs/method.md`). `K`: K chosen by the K rule at d. `gap_vs_d2`: silhouette gap above the
matched Gaussian noise baseline at d minus that at d = 2 (C1 requires at least +0.02). `stability_median_ari`,
`stability_median_ari_d2`: median pairwise ARI over 100 subsamples of 80 % (C2: not lower than d = 2 by more than
0.05). `k_repeat_share`, `k_repeat_share_d2`: share of subsamples in which the K rule repeats K (C3: not lower by more
than 0.10). `missing_height_v`, `missing_height_v_d2`: Cramér's V between type and "unit without any measured height"
(E1 excludes d if V exceeds that of d = 2 by more than 0.10). `e1_excluded`, `e2_excluded` (E2: no admissible K),
`c1_met`, `c2_met`, `c3_met`, `predefined` (a candidate when the rule was fixed on 22 October 2026),
`qualifies`, `adopted` (the smallest qualifying d; the thirteen-city image model keeps the baseline d = 2, which has
no row). The final models' silhouette, gap, stability and K repeatability are in `results/<set>/models.csv` (its gap
comes from the final fit with its own noise draws).

### robustness/fusion_weight_sensitivity.csv
Pooled three-city combined model (eight whitened components) with the morphometric share of the total input
variance `morpho_share` = 0.3–0.7 (0.5 adopted). `K_setting`: `rule` (K chosen by the K rule) or `10`; `K`;
`ari_vs_adopted_C`: ARI with the adopted combined classification; `ami_vs_A`, `ami_vs_B`: AMI with the pooled A and
B classifications; `cramers_v_city`: Cramér's V of type and city; `year_eta2H`.

### robustness/imagery_source_sensitivity.csv
B and C refitted at their adopted d after Manhattan and Amsterdam were re-embedded from Esri World Imagery (the Tel
Aviv-Yafo source) with the shared component centroids. `model`: `pooled` or the city model (`MAN`, `AMS`);
`K_adopted`, `K_rule_swapped`; `ari_vs_adopted_at_adopted_K`, `ari_vs_adopted_rule_K`; `ari_within_<city>`: the pooled
partitions compared within each city; `cramers_v_city_<source>`, `year_eta2H_<source>`,
`landuse_entropy_eta2H_<source>` and `year_eta2H_<city>_<source>` with `<source>` = `adopted` or `swapped` (pooled
model; blank for the city-model rows). Land-use composition was not reassessed.

### image_support/spatial_support.csv
Three-city blocks by `city` (`all` = the three cities). `share_bbox_extent_gt_154m`: share of blocks whose
bounding-box side exceeds 154 m; `share_inside_154m`, `share_inside_169m`: share of blocks with at least 99 % of
their area inside the embedding (154 m) or component (169 m) window; `median_block_share_in_<w>`,
`q10_block_share_in_154m`: median and 10th percentile of the share of the block inside the window;
`median_window_share_in_block_<w>`: median share of the window covered by the block.

### representations/
- `morphometric_descriptor_dictionary.csv`: `group`, `descriptor`, `definition`, `unit`, `aggregation` (46 rows).
- `image_measure_dictionary.csv`: `group`, `measure`, `definition`, `unit` (23 rows). Every measure is computed on
  the 128 × 128 component map (1.32 m cells) of the 169 m window centred on the unit, including its surroundings;
  in representation B each measure is standardised and weighted 1.5 next to the 50 embedding components.
- `image_component_names.csv`: `set`, `city`, `component` (c0–c4), `name`. The five visual components were fitted once
  using patch features from sampled blocks in the earlier study areas and applied unchanged across all cities in both
  study samples. Their names come from street, footprint and greenness enrichment in each city, so the same id can
  carry different names in different cities (three-city sample: c1 roads/paving and c4 buildings everywhere; c2 and c3
  open ground 2 and vegetation in Tel Aviv-Yafo, vegetation and open ground 2 in Manhattan and Amsterdam). The
  analysis uses the ids.
- `descriptor_group_mapping.csv`: `descriptor_set` (`morphometric`, `image`), `measure`, `dictionary_group` (the
  group in the dictionary), `eta2_group` (the group of the η² values), `note`. The η² groups use the analysis-code
  names: block geometry = unit geometry, arrangement and adjacency = arrangement, surrounding context = context;
  `courtyards_per_blg` is under arrangement in the dictionary and under building size and shape in the η² groups;
  component mix = mix entropy, mix dominance and boundary share. The embedding group (`Embedding (PCA 50)`) holds
  the 50 principal components of the embedding (no named columns).
- `descriptor_group_eta2_pooled.csv`: `track` (pooled classification), `descriptor_set`, `group`, `n_measures`,
  `mean_eta2`: the arithmetic mean over the group's standardised measures of η² = between-type / total sum of
  squares.

### type_profiles/
- `pooled_type_profiles_three_cities.csv`: `track`, `type` (computational id), `code` (publication code), `name` (as
  `results/three_cities/types.csv`; rows in type order),
  `blocks`, `blocks_<city>`, and type medians of `block_area_ha`, `gsi`, `fsi`, `height_m` (footprint-weighted mean
  building height), `mean_footprint_m2`, `buildings`, `shared_walls` (shared-wall ratio), `street_edge`
  (street-edge share) and `share_c0`–`share_c4` (image-component shares of the 169 m window). `types.csv` gives
  height and footprint to 0.1.
- `representative_blocks_three_cities.csv`: `track`, `type` (computational id), `code` (publication code), `slot`,
  `block_key`, `city`, `block_id`. Figure 4 shows slots 1–3 of the combined types; Figure S2 shows slot 1 of the
  morphometric and image types.

### external_assessment/
- `matched_k_all_measures.csv`: `track`, `K`, `adopted`, `year_eta2H`, `landuse_entropy_eta2H`, `landuse_modal_v`
  (all blocks) and `year_eta2H_<city>`, `landuse_entropy_eta2H_<city>` (the pooled model within each city).
- `effect_sizes_by_scope.csv`: `model` (`pooled` or the city of a city model), `scope`, `contrast`, `K`, `statistic`
  (`year_eta2H`, `landuse_composition_r2`), `point`, `ci_low`, `ci_high`.
- `paired_bootstrap_eta2_all.csv`: `statistic` (`year_eta2H`, `landuse_entropy_eta2H`), `contrast`, `K`, `point`,
  `ci_low`, `ci_high`, `share_positive` (paired differences only). Pooled models over all blocks.
- `landuse_composition_r2_points.csv`: `track`, `K`, `adopted`, `scope`, `n` (blocks with land-use records), `types`
  (types present), `types_ge_10` (types with at least 10 blocks; within cities), `landuse_composition_r2`.
- `landuse_composition_r2_bootstrap.csv`: `scope`, `contrast`, `K`, `point`, `ci_low`, `ci_high`, `share_positive`.
- `landuse_dispersion_permdisp.csv`: `scope`, `track`, `K`, `types_ge_10`, `F`, `p` (199 permutations, so 0.005 is
  the smallest value), `dispersion_min`, `dispersion_median`, `dispersion_max` (mean distance to the type centroid
  in principal-coordinate space). `landuse_dispersion_by_type.csv`: `scope`, `track`, `K`, `type` (computational id),
  `type_code`, `mean_distance_to_centroid`, `n`. Types with at least 10 blocks in the scope. B and C at K = 10 are the
  published classifications (`type_code` = publication code); A at K = 10 is the matched-K refit, not a published
  classification (no `type_code`).
- `landuse_mixing_entropy_effect_sizes.csv`: `model`, `scope`, `track`, `K`, `n`, `landuse_entropy_eta2H` (no
  intervals were computed for these values).

Single-representation intervals at K = 10 for B and C (whose adopted K is 10) come from the adopted-K bootstrap run
and are the intervals of Figure 7a; A at K = 10 and the paired differences come from the K = 10 run (Supplementary Table S3). Each
run uses its own resampling draws.

### tel_aviv_dominant_morphometric_type/
The dominant pooled morphometric type in Tel Aviv-Yafo: A3 (A, K = 8; computational id 2; 986 blocks); image types =
pooled B (K = 10). `B_type`: computational id of the image type (as in `assignments.csv`); `B_code`: its publication
code. Rows in type order.
- `profiles.csv`: one row per principal image subgroup (`B_type`, `B_code`, at least 30 blocks) and `all`: `blocks`,
  `blocks_dated`, construction-year `year_median`, `year_q25`, `year_q75`, `share_before_1950`, `share_from_1980`
  (of dated blocks); medians of `block_area_ha`, `gsi`, `fsi`, `height_m`, `mean_footprint_m2`, `buildings`,
  `shared_walls`, `street_edge`, `share_c0`–`share_c4` (Tel Aviv-Yafo names: c0 open ground 1, c1 roads/paving, c2
  open ground 2, c3 vegetation, c4 buildings); `x_median`, `y_median` (block centroids, UTM zone 36N, m);
  `median_block_share_in_154m`, `share_inside_154m` (as in `image_support/`); `image_luminance`,
  `image_excess_green` (medians over the 169 m window).
- `crosstab.csv`: `B_type`, `B_code`, `blocks_in_dominant_type`, `share_of_dominant_type`, `blocks_of_type_TLV`,
  `share_of_type_TLV_in_dominant_type`.
- `separation_summary.csv`: `measures`, `median_eta2`, `max_eta2`, `top_five` - η² of each standardised measure
  between the four principal image subgroups; every measure: `descriptor_eta2.csv` (`descriptor`) and
  `component_eta2.csv` (`measure`), column `eta2_within_type_by_image_type`.
- `year_eta.csv`: `scope` (`TLV dominant-type blocks`, `TLV other blocks`, `TLV all blocks`), `grouping`,
  `year_eta2H`, `n` (dated blocks), `ci_low`, `ci_high` (spatial bootstrap). The estimate within location groups is
  computed in each of the four coordinate groups with at least 30 dated blocks and averaged with weights equal to its
  dated blocks; the city-wide rows (all blocks, other blocks) are given for reference. The coordinate groups come
  from K-means (ten initialisations, seed 42) on the polygon centroids of all 986 A3 blocks (UTM zone 36N,
  EPSG:32636), with as many groups as principal image subgroups (four). `n` counts the dated blocks of the scope;
  types with fewer than three dated blocks are left out of the effect size (the image-type estimate uses 921 of the
  923 dated A3 blocks, in seven types), and the bootstrap holds the group assignments fixed.
- `representatives.csv`: `B_type`, `B_code`, `block_key`, `block_id`, `dist_to_type_centre` (the blocks of Figure
  8).
- `subgroup_distributions.csv`: the numbers shown in Figure 8. One row per principal image subgroup (`B_type`,
  `B_code`) or the four together (`four`) and `measure` (`height_m`, `gsi`, `mean_footprint_m2`, `block_area_ha`,
  `share_c3` vegetation, `share_c1` roads/paving, `construction_year` of the dated blocks): `n` and the 10th, 25th,
  50th, 75th and 90th percentiles (`q10`, `q25`, `median`, `q75`, `q90`). The figure draws the interquartile ranges
  and medians of the six measures (reference lines: medians of the four together) and the construction-year
  percentiles; the medians equal those of `profiles.csv`.

The comparison of construction-year associations between the image types and four groups of block coordinates
(`year_eta.csv`, `grouping` = `location only ...` and the within-location estimate) is a supplementary exploratory
analysis (Supplementary Section S3); the main text of the article does not report it.

## Selection of the representative blocks and units

- **Figure 4 and Figure S2** (`type_profiles/representative_blocks_three_cities.csv`): for each pooled type, one
  slot per city holding at least 10 blocks of the type, in decreasing order of those blocks (remaining slots from the
  city holding most); in each slot, the block of that city nearest the type's median profile among blocks with at
  least 80 % of buildings with a measured height (any block of the city if none qualifies). Profile: log block
  area, GSI, footprint-weighted mean height, log mean footprint, log(1 + buildings), shared-wall ratio and
  street-edge share, each centred on its median and divided by its standard deviation over all blocks. Figure 4
  shows three slots per combined type; Figure S2 the first slot of each morphometric and image type.
- **Figure 8** (`tel_aviv_dominant_morphometric_type/representatives.csv`): for each principal image subgroup of A3,
  the A3 block with an eligible construction year nearest the Tel Aviv-Yafo A3 centroid in the adopted (whitened)
  morphometric space.
- **Figure 10** (`results/thirteen_cities/type_examples/examples.csv`): the rules in that folder's
  `README.md` (Supplementary Section S4): one row per morphological family plus the high-rise type, up to four
  cities each, the city's most typical unit of the type.
- **Figure S4** (`results/thirteen_cities/type_examples/examples_figure_s4.csv`): the nine pooled
  combined types that Figure 10 does not show (U2, U3, U4, U5, U6, U8, U11, U12, U14), with the city and unit rules
  of Figure 10; a type present in fewer than four cities is shown in its present cities only.

## Relationship to the earlier studies

- Morphometric framework (anonymised, under review): 3,850 blocks in three cities of one country; 57 descriptors (46
  morphometric, ten building-form shares from a supervised detector, one classified-building count). Retained here:
  the 46 morphometric descriptors and the 1,590 Tel Aviv-Yafo blocks; excluded: the eleven detector-derived
  variables. Manhattan and Amsterdam were not part of that sample.
- Self-supervised framework (anonymised, 2026): 2,879 image tiles, DINO ViT-B/16, four learned components,
  396-dimensional representation, eleven clusters. Here: DINOv3 ViT-L/16 SAT-493M, five components and a revised
  representation. The five components were fitted once using MiniBatch K-means on DINOv3 patch features of 169 m
  windows centred on blocks sampled in the earlier study areas (a new sample, not the earlier tiles), with a
  documented configuration of 80 blocks per area and a fixed random seed (42). The exact fitting sample was not
  retained: the actual sample membership, including whether every earlier study area contributed, and the exact
  windows are no longer recoverable. However, the original fitted centroids are released with the code
  (`packages/urban-block-morphology-ssl/configs/study_components.npz`), enabling reproducible application of the
  same five components across all cities in both samples. The component names are interpretive labels, not
  validated semantic segmentation.

## Recurrence of the pooled types

Rules (Supplementary Section S2): a type is present in a city at a city-normalised share of at least 15 % (three
cities) or 0.5/13 (thirteen cities), and city-concentrated if one city holds at least 70 % or 50 % of it. Three
cities: C7 is the only combined type present in all three cities (`type_profiles/city_normalised_composition_three_cities.csv`).
Thirteen cities, computed from `results/thirteen_cities/assignments.csv`: the combined classification has five
city-concentrated types (U3, U4, U6, U10, U11), the morphometric and image classifications one each (thirteen-city
A9 and B2); no combined or image type is present in ten or more cities (at most nine: U13, B7), whereas the
morphometric type A10 is present in twelve. The classifications differ in K and retained dimensions, so these
counts are descriptive.

## Curation record

- Values are copied digit for digit from the study outputs; nothing is recomputed or rounded here, and every
  file holds one value per model, statistic and scope.
- Outputs of analyses that the article does not report are not included; the reference-sample composition of the
  pooled types, which the article no longer shows as a figure, is kept as
  `type_profiles/city_normalised_composition_three_cities.csv`.
- Publication codes follow `results/type_numbering.csv`; `type` columns keep the computational ids.
- The Tel Aviv-Yafo comparison with coordinate groups is a supplementary exploratory analysis (Section S3).
- Earlier states of every file remain in the Git history of `main`; the complete study outputs remain with the
  authors.
