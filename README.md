# cross-city-block-morphology

Study repository of the article *Measuring and Learning Urban Form: A Cross-City
Comparison of Morphometric and Self-Supervised Representations* (under review). It holds the configurations of the study's two city sets, a check that
refits every model of the article with the pinned packages and compares it block by
block with the published labels, the results tables, and the interactive dashboard.

Everything of the article is in this repository. The code of the three classifications is
included as Git submodules in `packages/`, pinned at v1.0.0; each package has its own
documentation, tests and verification.

| classification | package (v1.0.0), in `packages/` | what it does |
|---|---|---|
| A · morphometric | `urban-block-morphology-morphometric` · https://github.com/cdml-lab/urban-block-morphology-morphometric | blocks, sampling units and 46 morphometric descriptors from building footprints, heights and streets |
| B · image (DINOv3) | `urban-block-morphology-ssl` · https://github.com/cdml-lab/urban-block-morphology-ssl | block crops of aerial imagery, a frozen DINOv3 ViT-L/16 satellite backbone and 23 component-structure measures |
| C · combined | `urban-block-morphology-united` · https://github.com/cdml-lab/urban-block-morphology-united | variance-balanced feature fusion: A and B scaled to equal total variance before the final PCA |

The three build on the core package `urban-block-morphology` v1.0.0 (blocks, descriptors,
K rule), which `requirements.txt` installs.

Every classification uses the same model: whitened PCA with d components, K-means, and
one rule for the number of types K (every type holds at least 12 blocks, K is at or above
the inertia elbow, the best combined quality score wins; a K that meets only one condition
is reported as a fallback).

## Repository structure

| path | content |
|---|---|
| `configs/` | settings of every model of the two city sets |
| `packages/` | the three classification packages (Git submodules, v1.0.0) |
| `scripts/check_reproduction.py` | refits every model and compares it with the published labels |
| `scripts/check_type_numbering.py` | checks the type numbering table against the types tables |
| `results/three_cities/`, `results/thirteen_cities/` | primary results: the types of every block, every model with its selection and stability diagnostics, every type |
| `results/type_numbering.csv` | the publication numbering of the pooled types: computational cluster id → number, code, name, colour, ordering group |
| `results/supplementary_archive/` | extended results of the supplementary material (Supplementary Section S9) |
| `results/thirteen_cities/revision_type_examples/` | thirteen-city type profiles by city and the units shown in Figure 10 |
| `verification/` | reproduction reports and the implementation check of the land-use composition R² |
| `docs/` | the dashboard (`index.html`, served by GitHub Pages) and the documentation: method, results, reproduction, data, dashboard |
| `environment.yml`, `requirements.txt`, `requirements-lock.txt` | environments |
| `CITATION.cff`, `LICENSE`, `VERSIONS.md` | citation, licence, versions used together |

## Dashboard

All blocks of both city sets, the pooled models of the three classifications (the article's
primary framework) and the supplementary city models, building heights, coverage and intensity, in 2D and 3D. The dashboard is
one self-contained file, `docs/index.html` (41 MB):

- view in the browser: https://cdml-lab.github.io/cross-city-block-morphology/
- view in the browser, anonymised copy for peer review: https://anonymous.4open.science/w/crosscityblockmorphology/
- download the current file: https://github.com/cdml-lab/cross-city-block-morphology/blob/main/docs/index.html
- download the archived file of release v1.0.0: https://www.github.com/cdml-lab/cross-city-block-morphology/releases/download/v1.0.0/block-morphology-studio.html

The cities are stored compressed inside the page
and unpacked when they are first shown, so the page also opens directly from disk. The
3D maps need WebGL 2 and an internet connection for deck.gl and the background maps
(`docs/dashboard.md`).

## City sets

| set | cities (pooling order) | blocks | d (A / B / C) | pooled K (A / B / C) |
|---|---|---|---|---|
| three-city | Tel Aviv-Yafo, Manhattan, Amsterdam | 7,556 | 5 / 5 / 8 | 8 / 10 / 10 |
| thirteen-city | the three, Montreal, Barcelona, Rio de Janeiro, São Paulo, Nairobi, Cairo, Lagos, Mumbai, Tokyo, Sydney | 42,470 sampling units | 5 / 2 / 5 | 12 / 11 / 14 |

Each set has one pooled model per classification and one model per city: 12 models in the
three-city set and 42 in the thirteen-city set, 54 in all. The settings of every model are
in `configs/three_cities.yaml` and `configs/thirteen_cities.yaml`; how d was decided is in
`docs/method.md`.

## Install

```bash
git clone --recursive https://github.com/cdml-lab/cross-city-block-morphology.git
cd cross-city-block-morphology
python -m venv .venv            # then activate it
pip install -r requirements.txt # the core and the three packages at v1.0.0
# or: conda env create -f environment.yml
```

Without `--recursive`, `packages/` stays empty (`git submodule update --init` fills it);
`requirements.txt` installs the packages from their repositories either way.

Exact versions of the verification run: `requirements-lock.txt`.

## Reproduce the models

```bash
python scripts/check_reproduction.py configs/three_cities.yaml    --inputs ../study-inputs/three_cities
python scripts/check_reproduction.py configs/thirteen_cities.yaml --inputs ../study-inputs/thirteen_cities
```

The script refits each model with the packages and compares it with
`results/<set>/assignments.csv`. A model passes when K and the rule status equal the
published ones, the partition is identical (ARI = 1, identical type numbers) and, where the
study's K sweep is given, every K-sweep value matches. It prints `REPRODUCTION_OK` or
`REPRODUCTION_DIFFERS`.

The inputs are the study's descriptor tables (Track A) and image features (Track B). The
image features are derived from licensed aerial imagery and are not part of this
repository (`docs/reproduction.md`). All 54 models were reproduced exactly on 8 November
2026 (`verification/`).

## Results

Primary results, reproduced by `scripts/check_reproduction.py` (`docs/results.md` documents
every column):

| file | content |
|---|---|
| `results/<set>/assignments.csv` | every block: city-model and pooled-model type of A, B and C |
| `results/<set>/types.csv` | every type of every model: code, name, colour, blocks, median profile |
| `results/type_numbering.csv` | the pooled types of both sets: computational cluster id, publication number and code, name, colour, ordering group |
| `results/<set>/models.csv` | every model: d, K, rule status, silhouette, gap above noise, stability, K repeatability |

Block keys are `<city>-<block_id>`, as in the packages' outputs.

Type identifiers: `assignments.csv` and the `type` column of `types.csv` hold the computational cluster ids
(0-based) that the packages return. The article numbers the pooled types of each classification from 1 in a
morphological sequence (perimeter blocks; fine- and medium-grain blocks; large-footprint and high-rise blocks;
open blocks and superblocks) and writes them A1–A8, B1–B10 and C1–C10 in the three-city set and U1–U14 for the
thirteen-city combined types (thirteen-city A1–A12 and B1–B11 in this repository and the dashboard).
`results/type_numbering.csv` maps every computational id to its number, code, name and colour; the `code` and
`colour` of the pooled rows of `types.csv` are taken from it. City models keep their own ids (`code` =
`<track><type>`).

Supplementary results: the extended results that the supplementary material cites
(Supplementary Section S9) are aggregate statistics in `results/supplementary_archive/`;
its `README.md` gives the index, the conventions, every column, the
selection rules of the representative blocks and the relationship to the earlier studies.
They cover model selection, robustness, the primary external assessments (construction year
and land-use composition), the secondary land-use measures (mixing entropy and modal use) and
the Tel Aviv-Yafo case. Archive index (paths from the repository root):

| folder | files | content |
|---|---|---|
| `results/supplementary_archive/model_selection/` | `dimensionality_rule_diagnostics.csv` | every candidate d and criterion of the dimensionality rule |
| `results/supplementary_archive/robustness/` | `fusion_weight_sensitivity.csv`, `imagery_source_sensitivity.csv` | fusion-weight and imagery-source sensitivity |
| `results/supplementary_archive/image_support/` | `spatial_support.csv` | image-window coverage by city |
| `results/supplementary_archive/representations/` | `morphometric_descriptor_dictionary.csv`, `image_measure_dictionary.csv`, `image_component_names.csv`, `descriptor_group_mapping.csv`, `descriptor_group_eta2_pooled.csv` | the 46 descriptors and 23 image measures, the image-component names, the descriptor groups and their η² (Figure 6) |
| `results/supplementary_archive/type_profiles/` | `pooled_type_profiles_three_cities.csv`, `representative_blocks_three_cities.csv`, `city_normalised_composition_three_cities.csv` | the 28 pooled type profiles, the blocks of Figures 4 and S2, and the city-normalised composition of the pooled types (Section 4.4) |
| `results/supplementary_archive/external_assessment/` | `matched_k_all_measures.csv`, `effect_sizes_by_scope.csv`, `paired_bootstrap_eta2_all.csv`, `landuse_composition_r2_points.csv`, `landuse_composition_r2_bootstrap.csv`, `landuse_dispersion_permdisp.csv`, `landuse_dispersion_by_type.csv`, `landuse_mixing_entropy_effect_sizes.csv` | construction year and land use: matched K, city and pooled models, paired spatial bootstrap, dispersion, mixing entropy |
| `results/supplementary_archive/tel_aviv_dominant_morphometric_type/` | `profiles.csv`, `crosstab.csv`, `separation_summary.csv`, `descriptor_eta2.csv`, `component_eta2.csv`, `year_eta.csv`, `representatives.csv` | the dominant Tel Aviv-Yafo morphometric type (A3) by image type |
| `results/thirteen_cities/revision_type_examples/` | `type_city_profiles.csv`, `type_summary.csv`, `examples.csv` | thirteen-city type profiles by city and the units of Figure 10 (rules in its `README.md`) |
| `verification/` | `landuse_permanova_check.csv` | implementation check of the land-use composition R² |

## Not included

- aerial imagery and image crops (provider terms);
- DINOv3 weights (distributed by Meta under the DINOv3 licence; downloaded by the user);
- the image embeddings and structure measures (derived from licensed imagery);
- construction-year and land-use layers (from the municipal and national sources cited
  in the article); only aggregate effect sizes computed from them after fitting are archived
  (`results/supplementary_archive/`).

Materials marked as not included are shared for research use on request: open an issue
in this repository or contact the corresponding author of the article; requests are
subject to approval and to the terms of the source data.

## Licence and citation

Code: MIT (`LICENSE`). Results tables and the dashboard's map data: derived from
OpenStreetMap (© OpenStreetMap contributors, ODbL 1.0) and Overture Maps data, with
building heights from 3D-GloBFP and Open Buildings 2.5D (CC BY 4.0) and municipal open
data (`docs/data.md`). Please cite with `CITATION.cff`.

## Revision record

Release v1.0.0 is the archived state of 8 November 2026 and is unchanged. Later changes on
`main` are documented here; models, classifications and results tables of v1.0.0 are not
modified.

- 2026-12-14 — Section 4.4 revision of the article: the thirteen-city examples (now Figure 10)
  follow new rules: one row per morphological family (the family's type present in most cities:
  U1, U7, U9, U13) plus the high-rise type U10, up to four cities each (one per continent,
  completed by normalised mass), and in each city the unit nearest the type's median profile in
  that city (`results/thirteen_cities/revision_type_examples/`, rules in its `README.md`; the 13
  units of the earlier rules remain in the history). The reference-sample composition figure
  (Figure 8 of the submitted article) is no longer in the article; its values are archived as
  `results/supplementary_archive/type_profiles/city_normalised_composition_three_cities.csv`.
  Types concentrated in one city are called city-concentrated (the column `city_specific` of
  `type_summary.csv` keeps its name). Figure 6 of the submitted article was split: the
  descriptor-group η² values are Figure 6 and the Tel Aviv-Yafo A3 case is Figure 8; the
  thirteen-city figures are Figures 9 and 10. Dashboard: the per-city scope is marked as
  supplementary to the pooled classifications. Models, classifications, assignments, type
  codes, names and colours are unchanged.
- 2026-12-13 — morphological type numbering, following the revised article: the pooled types of
  each classification are numbered from 1 in a morphological sequence (perimeter blocks;
  fine- and medium-grain blocks; large-footprint and high-rise blocks; open blocks and
  superblocks) and coloured by these groups. New `results/type_numbering.csv` maps the
  computational cluster ids to the publication numbers, codes, names and colours. In
  `results/<set>/types.csv` the `code` and `colour` of the pooled rows follow the table and the
  pooled rows are in type order (thirteen-city combined: U1–U14, previously C0–C13 here and
  U0–U13 in the article); every other value, `assignments.csv` and `models.csv` are unchanged.
  Archive: publication codes and type order in `type_profiles/`, added `type_code` and `B_code`
  columns, and the former `tel_aviv_a2/` is `tel_aviv_dominant_morphometric_type/` with
  numbering-independent column names (A2 was the computational id 2, now A3); no archived
  value changed. Dashboard: in the pooled scopes, labels "code · name", legends in type order
  and the colours of the article; block labels unchanged. `scripts/check_type_numbering.py`
  checks the table. The supplement cross-references of the README files follow the final
  supplementary material (index in Section S9). Earlier entries below use the codes of their
  time. Models, classifications and the release files of v1.0.0 are unchanged.
- 2026-11-25 — manuscript revision: article title and terminology (Track C is called
  *combined*; the package name `urban-block-morphology-united` is kept so that links stay
  valid); documentation of the spatial support of the image representation
  (`docs/method.md`); morphological examples of the thirteen-city types
  (`results/thirteen_cities/revision_type_examples/`). External reference layers
  (construction year, land use) remain outside the repository.
- 2026-11-25 (second round) — the supplementary material was consolidated; its extended
  tables and diagnostics are archived in `results/supplementary_archive/` and cited there by
  file (Supplementary Section S13). The proposed name of thirteen-city type U8 (`results/thirteen_cities/types.csv`,
  C8 of the pooled model) changed from *Fine-grain low-rise superblocks* to *Low-rise superblocks*,
  because the footprints of its cities range from fine to large grain; its identifier, members
  and profile are unchanged. Dashboard: title and labels follow the article (*combined*, *image*).
- 2026-11-26 — the supplementary archive follows the final Supplementary Section S13: outputs of
  analyses that the article no longer reports were removed (one table, and the corresponding
  columns and rows of three mixed tables; every other value is unchanged); the previous state
  remains in the history of `main` (commit `197eab8`). The links of the README and of
  `docs/dashboard.md` also work in the anonymised copy for peer review. Models,
  classifications, results tables and the release files of v1.0.0 are unchanged.
- 2026-12-09 — streamlined reporting and curation of the supplementary archive, following the
  final supplementary material: analyses that the article no longer reports were removed (the
  independent-block bootstrap rows, the paired contrasts at the adopted K, the combined-type
  rows of the Tel Aviv-Yafo A2 analysis and the NMI columns of the imagery-source
  sensitivity); repeated quantities were reduced to one value per model, statistic and scope;
  all archive tables and the thirteen-city example tables follow one naming convention
  (statistics, K and adopted, model and scope, block keys, units; the A2 block area is now in
  ha, its earlier column held m²); the dimensionality diagnostics and the pooled type profiles
  come from the full study outputs. New documentation tables: the descriptor and image-measure
  dictionaries, the image-component names, the descriptor-group mapping and the values of
  Figure 6b (`representations/`), the complete pooled type profiles and the representative
  blocks of Figures 4 and S2 (`type_profiles/`). The PERMANOVA implementation check moved to
  `verification/`. Values are copied digit for digit from the study outputs; no result changed
  (details: curation record of the archive `README.md`). The previous state remains in the
  history of `main` (commit `591017f`). Models, classifications, results tables
  (`results/<set>/`), the dashboard and the release files of v1.0.0 are unchanged.
