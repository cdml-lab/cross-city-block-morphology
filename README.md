# cross-city-block-morphology

Study repository of the article *Measuring and Learning Urban Form: A Cross-City
Comparison of Morphometric and Self-Supervised Representations* (under review). It holds the configurations of the study's two city sets, a check that
refits every model of the article with the pinned packages and compares it block by
block with the published labels, the results tables, and the interactive dashboard.

The computational materials of the article are in this repository. The code of the three
classifications is included as Git submodules in `packages/`, pinned at v1.0.0; each package has
its own documentation, tests and verification. The numbers behind the article's figures and tables
are in `results/`; the figure-drawing and manuscript-production scripts are not part of the
repository.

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
| `results/supplementary_archive/` | extended results cited by the supplementary material |
| `results/thirteen_cities/type_examples/` | thirteen-city type profiles by city and the units shown in Figure 10 and Supplementary Figure S4 |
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

The packages' configurations name these sets GLOBAL (the three-city set) and UNIVERSAL (the thirteen-city set).
Their LOCAL set comes from an earlier study and is not part of this article; the examples and verification records
of the image and combined packages (`urban-block-morphology-ssl`, `urban-block-morphology-united`) cover that LOCAL
set. The models of this article are checked by `scripts/check_reproduction.py` (records in `verification/`).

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

## What is reproducible and what is archived

**Reproducible with the released code.** From the study inputs (`docs/reproduction.md`), the packages at v1.0.0 and
`scripts/check_reproduction.py` refit all 54 models and reproduce:

- the type of every block in every model (`results/<set>/assignments.csv`) and therefore the number of blocks of
  every type in `results/<set>/types.csv`;
- the model selection at the configured d: K, the status of the K rule and the K sweeps, including the silhouette,
  gap above noise, elbow and smallest type in `results/<set>/models.csv`.

The inputs are computed with the same packages: the descriptors and sampling units from open data
(`urban-block-morphology-morphometric`) and the image features from aerial imagery (`urban-block-morphology-ssl`;
the imagery is licensed and not included, and the study's features are available on request). The type medians in
`types.csv` follow from the reproduced types and the descriptors. The partition stability and K repeatability in
`models.csv` were computed with the stability procedure of the packages (100 refits on 80 % subsamples and 100 K
repeats; the packages' defaults use fewer); `scripts/check_reproduction.py` does not recompute them.

**Archived numerical results.** The following values were computed after fitting with the study's analysis scripts,
which are not part of this repository, partly from data that are not included (construction-year and land-use
records, aerial imagery). They are provided as numbers and are not recomputed by the code of this repository:

- `results/supplementary_archive/`: the dimensionality-rule diagnostics that set d, the fusion-weight and
  imagery-source sensitivity, the image-window coverage, the descriptor-group η² (Figure 6), the pooled type
  profiles, representative blocks and city-normalised composition, the construction-year and land-use assessments
  (matched K, effect sizes with spatial bootstrap intervals, composition R², dispersion, mixing entropy, modal use)
  and the Tel Aviv-Yafo case (Figure 8);
- `results/thirteen_cities/type_examples/`: the thirteen-city type profiles by city and the units of Figure 10 and
  Supplementary Figure S4;
- `verification/landuse_permanova_check.csv`: the implementation check of the composition R².

`results/type_numbering.csv` records the article's numbering of the pooled types; `scripts/check_type_numbering.py`
checks it against the types tables.

## Results

Primary results (`docs/results.md` documents every column; what `scripts/check_reproduction.py` reproduces is listed
above):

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
are archived aggregate statistics in `results/supplementary_archive/`;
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
| `results/supplementary_archive/tel_aviv_dominant_morphometric_type/` | `profiles.csv`, `subgroup_distributions.csv`, `crosstab.csv`, `separation_summary.csv`, `descriptor_eta2.csv`, `component_eta2.csv`, `year_eta.csv`, `representatives.csv` | the dominant Tel Aviv-Yafo morphometric type (A3) by image type: the numbers of Figure 8, and the exploratory comparison with coordinate groups (Supplementary Section S3) |
| `results/thirteen_cities/type_examples/` | `type_city_profiles.csv`, `type_summary.csv`, `examples.csv`, `examples_figure_s4.csv` | thirteen-city type profiles by city and the units of Figure 10 and Supplementary Figure S4 (rules in its `README.md`) |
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

## Changes since release v1.0.0

Release v1.0.0 (8 November 2026) is the archived state and is unchanged. The current `main` keeps its models,
configurations, assignments and model diagnostics, and adds the documentation and reporting files of the revised
article:

- `results/type_numbering.csv`: the article's numbering of the pooled types; the `code` and `colour` of the pooled
  rows of `results/<set>/types.csv` follow it, and the computational ids are unchanged;
- `results/supplementary_archive/`: the extended results cited by the supplementary material, one value per model, statistic and scope, including the numbers of Figure 8 and the exploratory Tel Aviv-Yafo
  comparison with coordinate groups (Supplementary Section S3);
- `results/thirteen_cities/type_examples/`: thirteen-city type profiles by city and the units of Figure 10
  and Supplementary Figure S4 (`examples_figure_s4.csv`, the nine pooled combined types that Figure 10 does not show);
- the technical details that the restructured supplementary material (Sections S1–S4) summarises: `docs/method.md`
  (data preparation, spatial units, image representation, model selection, assessment records), `docs/results.md`
  (naming vocabulary) and `results/supplementary_archive/README.md` (recurrence counts, Tel Aviv-Yafo details);
- `verification/landuse_permanova_check.csv`: the implementation check of the land-use composition R²;
- the article's terminology: representation C is called *combined* (the package name `urban-block-morphology-united`
  is kept so that links stay valid) and B *image*;
- the dashboard: the article's title, labels, type codes and colours, and the per-city scope marked as supplementary
  to the pooled classifications; block labels and data unchanged.

Outputs of analyses that the article does not report are not included. Earlier states of every file remain in the
Git history.
