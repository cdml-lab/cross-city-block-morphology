# Verification records

| file | content |
|---|---|
| `reproduction_three_cities.json` | `scripts/check_reproduction.py` on the three-city set: 12 models, REPRODUCTION_OK |
| `reproduction_thirteen_cities.json` | the same for the thirteen-city set: 42 models, REPRODUCTION_OK |
| `reproduction_three_cities_clean_github_install.json` | the three-city set in a clean environment installed from GitHub (`requirements.txt`): 12 models, REPRODUCTION_OK |
| `reproduction_thirteen_cities_clean_github_install.json` | the thirteen-city set in the same clean environment: 42 models, REPRODUCTION_OK |
| `landuse_permanova_check.csv` | implementation check of the land-use composition PERMANOVA R² (A, B, C at K = 10; Supplementary Section S3): `r2_weighted_form`, the distance form that gives the archived composition R² and its bootstrap; `r2_matched_k_code`, the implementation of the matched-K computation (equal to within 1e-7); on a random subsample of 1,500 blocks, the distance form (`r2_weighted_form_sub1500`) and the centroid form in principal-coordinate space with the negative-eigenvalue axes entering negatively (`r2_pcoa_centroid_sub1500`, identical) or left out (`r2_pcoa_positive_axes_only_sub1500`), and the share of negative eigenvalues (`negative_eigen_share_sub1500`). Moved here from `results/supplementary_archive/external_assessment/` on 9 December 2026 |

Each reproduction report lists, per model, the blocks, the expected and reproduced K and status, the ARI,
whether the type numbers are identical and the comparison of the K sweep, with the
package and library versions of the run (8 November 2026; `docs/reproduction.md`). The four reproduction records
name the morphometric package by its earlier module name, `blockmorph_global`; it was released as
`blockmorph_morphometric` (the same code, v1.0.0), and the records were not rerun.
