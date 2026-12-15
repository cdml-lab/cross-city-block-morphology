# Results tables

One folder per city set: `results/three_cities/` (7,556 blocks) and
`results/thirteen_cities/` (42,470 sampling units). Classifications: A morphometric, B image
(DINOv3), C combined (variance-balanced fusion). Type ids in `assignments.csv` and in the `type` column of
`types.csv` are the computational cluster ids (0-based); the publication codes of the pooled types, as in the
article and the dashboard, are in `types.csv` (`code`) and `results/type_numbering.csv`.

## assignments.csv
One row per block, in city order and within a city by `block_id`.

| column | content |
|---|---|
| `block_key` | `<city>-<block_id>`, as in the outputs of the packages |
| `area` | city code (TLV, MAN, AMS, MTL, BCN, RIO, SAO, NBO, CAI, LOS, BOM, TYO, SYD) |
| `block_id` | block number within the city |
| `A_city`, `B_city`, `C_city` | type (computational id) in the city model of the classification |
| `A_pooled`, `B_pooled`, `C_pooled` | type (computational id) in the pooled model of the set; publication code: `results/type_numbering.csv` |

Tel Aviv-Yafo, Manhattan and Amsterdam belong to both sets. Their blocks differ between
the sets where the thirteen-city set trims open blocks or splits mega-blocks, so each
set's file holds its own rows for them.

## types.csv
One row per type of every model; the pooled rows of each classification are in type order.

| column | content |
|---|---|
| `track`, `model`, `type` | classification, model (`pooled` or a city code) and computational type id |
| `code` | pooled models: publication code as in the article and the dashboard (`results/type_numbering.csv`; thirteen-city combined U1–U14); city models: `<track><type>` |
| `name` | name from the controlled vocabulary of the article (median block) |
| `colour` | colour in the article and the dashboard |
| `blocks` | number of blocks |
| `block_area_ha`, `gsi`, `fsi` | median block area, building coverage and floor-space index |
| `height_m` | median of the blocks' footprint-weighted mean building height |
| `mean_footprint_m2`, `buildings` | median mean footprint and median number of buildings |

## type_numbering.csv
One row per pooled type of both sets (65 rows): the publication numbering of the article.

| column | content |
|---|---|
| `set` | `three_cities` or `thirteen_cities` |
| `representation` | A, B or C |
| `cluster_id` | computational type id, as in `assignments.csv` and the `type` column of `types.csv` |
| `type_number`, `type_code` | publication number (1–K) and code (A, B, C; thirteen-city combined U) |
| `name` | name, as in `types.csv` |
| `colour` | colour in the article and the dashboard |
| `ordering_group` | 1 perimeter blocks, 2 fine- and medium-grain blocks, 3 large-footprint and high-rise blocks, 4 open blocks and superblocks |
| `previous_code`, `previous_colour` | code and colour in the first submission of the article (thirteen-city combined U0–U13), for comparison with it |

Within a classification, types are ordered by group (thresholds of the naming vocabulary: perimeter, street-edge
share ≥ 0.65 and shared-wall ratio ≥ 0.30; open, GSI ≤ 0.25 or unit area > 2.5 ha; large-footprint and
high-rise, mean footprint ≥ 700 m² or height ≥ 25 m), then by arrangement (partly attached before freestanding),
height class and FSI. The numbering is a presentation convention; it changes no assignment or result.
`python scripts/check_type_numbering.py` checks the table against `types.csv`.

Names describe the median block of a type. Height (footprint-weighted mean): low-rise < 10 m, mid-rise 10–25 m,
high-rise 25–40 m, towers ≥ 40 m. Grain (mean footprint): fine < 350 m², medium 350–700 m², coarse 700–1,000 m²,
large-footprint ≥ 1,000 m². Coverage: compact GSI ≥ 0.40, open GSI ≤ 0.25. Size: small < 0.5 ha, superblocks
> 2.5 ha. Perimeter blocks: street-edge share ≥ 0.65 and shared-wall ratio ≥ 0.30 (large from 1.0 ha); freestanding
(shared-wall ratio < 0.05) and partly attached (≥ 0.30) buildings distinguish otherwise identical names. Image
components are not used in names. The thirteen-city combined type U13 (low-rise superblocks) omits grain, because
its city medians range from fine to large-footprint grain.

## models.csv
One row per model.

| column | content |
|---|---|
| `track`, `model` | classification and model |
| `d` | components of the whitened PCA (`docs/method.md`) |
| `K`, `status` | number of types and the status of the K rule (`rule` or `fallback`) |
| `silhouette`, `gap_above_null` | silhouette at K and its gap above a matched Gaussian null |
| `elbow`, `smallest_type` | inertia elbow and blocks in the smallest type |
| `stability_median_ari`, `stability_q25`, `stability_q75` | partition stability over 100 refits on 80 % subsamples (quartiles for the city models) |
| `k_repeat_share` | share of the subsamples in which the K rule repeats K (where computed) |

## Extended results
The extended results of the supplementary material (`results/supplementary_archive/`) and the
thirteen-city type examples (`results/thirteen_cities/type_examples/`) are documented
in the `README.md` of each folder: index, conventions and every column.
