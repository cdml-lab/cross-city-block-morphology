# Method

The three classifications type the same blocks under the same `block_key`
(`<city>-<block_id>`). Their inputs, preprocessing and model are documented in the
packages; this page summarises them and records the settings of the two city sets.

## Blocks and sampling units
Blocks are street enclosures (momepy, OpenStreetMap streets) that contain buildings, at
least 1,500 m² and with building coverage of at least 3 %. In the thirteen-city set, open
blocks are trimmed to their built envelope and mega-blocks that hold several fabrics are
split into sampling units: along internal streets where available, by building patches,
or into partitions of about 150 buildings. Minor ways cut blocks where the street
hierarchy is incompletely mapped. The rules and parameters are in
`urban-block-morphology-morphometric` (`docs/method.md`, `configs/sets/thirteen_cities.yaml`).

The thirteen-city set has 280 analytical partitions (k-means on building centroids, about 150 buildings per unit):
Mumbai 157, Lagos 66, São Paulo 26, Rio de Janeiro 20, Nairobi 9 and Cairo 2. For partitions, thirteen boundary-
or size-dependent descriptors are set to missing before median imputation (listed in
`urban-block-morphology-morphometric`, `docs/method.md`). The sensitivity of the thirteen-city classifications to the
partition seed (42), the target size (150 buildings) or the exclusion of partitions was not tested, and no
informal-settlement label is used.

## A · morphometric
46 descriptors of block size and shape, built intensity, height, building size and shape,
arrangement, street interface and neighbourhood context, after an explicit missing-data
treatment (`urban-block-morphology`, descriptor set `morphometric46`; building sources and
height selection per city in `urban-block-morphology-morphometric`). No building-form input:
the supervised detector of the earlier framework is not used.

Building heights: in Tel Aviv-Yafo, the OpenStreetMap height, then 3D-GloBFP, then OpenStreetMap storeys × 3.2 m;
elsewhere the source selected for the city. Missing heights are filled with the median height of the unit's other
buildings or, if unavailable, of the ten nearest buildings with a known height; storey counts are converted at
3.2 m per storey. Building measures are computed with momepy 1.0, and the context descriptors average the
neighbouring units within 25 m (row-standardised fuzzy contiguity). Preprocessing: median imputation, log1p for
non-negative columns with absolute skewness above 1.5, winsorising at the 0.5 and 99.5 percentiles and
standardisation without group weights.

## B · image (DINOv3)
Each block is cut from the aerial image as a square crop centred on the block, with the
surroundings dimmed. A frozen DINOv3 ViT-L/16 backbone pretrained on 493 million
satellite images embeds the crop into 2,048 values (class token and mean patch token,
register tokens excluded), reduced by PCA to 50. Next to it, 23 component-structure
measures describe the shares, mixing, fragmentation and adjacency of vegetation, roads and
paving, roofs and open ground, weighted 1.5 after standardisation
(`urban-block-morphology-ssl`).

Component maps: 16 forward passes shifted by a quarter patch give a 128 × 128 grid of 1.32 m cells, refined by
guided filtering (He, Sun & Tang, 2013, https://doi.org/10.1109/TPAMI.2012.213) and SLIC superpixels (Achanta et
al., 2012, https://doi.org/10.1109/TPAMI.2012.120) before reassignment to the grid. The five visual components were
fitted once using MiniBatch K-means on DINOv3 patch features of 169 m windows centred on blocks sampled in the
study areas of the earlier framework (a new sample, not its grid tiles), with a documented configuration of 80
blocks per area and a fixed random seed (42). The exact fitting sample was not retained: the actual sample
membership, including whether every earlier study area contributed, and the exact windows are no longer
recoverable. However, the original fitted centroids are released with the code
(`packages/urban-block-morphology-ssl/configs/study_components.npz`; SHA-256 in that package's `VERSIONS.md`),
enabling reproducible application of the same five components to every city of both sets. The component names are
interpretive labels assigned after fitting (street and footprint enrichment, greenness), not validated semantic
segmentation; the analysis uses the component ids. In the ten cities added in the thirteen-city set, Esri World
Imagery was retrieved at zoom level 19.

Spatial support: both image windows are squares centred on the unit centroid (moved inside
the image extent where necessary). The embedding window (154 m) dims pixels outside the unit
to 35 % but keeps them in the input; the 23 component measures are computed over the whole
169 m structure window, not only inside the unit. In the three-city set the embedding window
covers at least 99 % of the block for 64.6 % of blocks (60.7–66.4 % by city) and the 169 m
window for 69.7 %; the median block occupies 33 % and 28 % of the two windows. The image
representation therefore describes each unit together with its immediate surroundings.

## C · combined
Variance-balanced feature fusion: the standardised morphometric matrix of A and the matrix
of B before its final PCA are each scaled to unit total variance and concatenated before
the final PCA, so neither set dominates by its number of columns. Equal input variance
does not imply that the resulting types depend equally on both sets
(package `urban-block-morphology-united`).

## Model
Whitened PCA with d components, K-means (10 initialisations, seed 42), K from 5 to 15
(5 to 25 for the pooled thirteen-city models, whose 13 cities hold more distinct fabrics).
K is chosen by one rule: every type holds at least 12 blocks, K is at or above the inertia
elbow, and among those K the best mean of the min–max normalised silhouette (Rousseeuw, 1987),
Calinski–Harabasz (Caliński & Harabasz, 1974) and inverted Davies–Bouldin (Davies & Bouldin, 1979) indices wins. If no K meets both
conditions, the best K that keeps every type at 12 blocks is reported as a **fallback**
(exploratory). One model in the study is a fallback: Tel Aviv-Yafo, B, three-city set
(K = 6). If no K keeps every type at 12 blocks, the best K at or above the elbow is the fallback.

Silhouette gap: the observed silhouette minus the mean silhouette of three standard-normal datasets with the same
n, d and K, each clustered with five K-means initialisations (Tibshirani, Walther & Hastie, 2001).

City models are fitted on one city; pooled models on all cities of a set, stacked in the
set's pooling order (K-means initialisation depends on the row order).

## Dimension d: the decision rule
**Predefined criteria.** The rule was fixed on 22 October 2026, before the models of the article were refitted, and
is applied once per classification and set, on the pooled model; the city models of a set
use the same d.

- **Candidates:** d ∈ {2, 5, 8}; for B and C of the thirteen-city set {2, 5}. Each
  candidate is evaluated at the K the K rule selects.
- **Exclusions:** E1, Cramér's V (Cramér, 1946) between type and "block without any measured height"
  exceeds that of d = 2 by more than 0.10; E2, no admissible K.
- **Improvement over d = 2, all three required:** C1, the silhouette gap above a matched
  Gaussian null exceeds that of d = 2 by at least 0.02; C2, the median pairwise ARI over
  100 subsamples (80 %) is not lower by more than 0.05; C3, the share of 100 subsamples in
  which the K rule repeats its K is not lower by more than 0.10.
- **Choice:** the smallest qualifying d; if none qualifies, d = 2.

Construction years and every other external variable play no part.

**Outcomes** (Summary of the dimensionality-selection outcomes, with the criterion that excluded each non-qualifying candidate; adopted d in bold):

| set | classification | d | K | C1 gap Δ | C2 stability (d vs 2) | C3 K repeat (d vs 2) | E1 V (d vs 2) | qualifies |
|---|---|---|---|---|---|---|---|---|
| three-city | A | **5** | 8 | +0.053 | 0.87 vs 0.88 | 85 % vs 31 % | 0.22 vs 0.19 | yes |
| three-city | B | **5** | 10 | +0.053 | 0.92 vs 0.84 | 100 % vs 77 % | 0.20 vs 0.13 | yes |
| three-city | B | 8 | 9 | +0.077 | 0.90 vs 0.84 | 96 % vs 77 % | 0.25 vs 0.13 ✗ | no (E1) |
| three-city | C | 5 | 8 | +0.067 | 0.71 vs 0.94 ✗ | 46 % vs 57 % ✗ | 0.22 vs 0.20 | no (C2, C3) |
| three-city | C | **8** | 10 | +0.071 | 0.90 vs 0.94 | 99 % vs 57 % | 0.23 vs 0.20 | yes |
| thirteen-city | A | **5** | 12 | +0.053 | 0.91 vs 0.81 | 98 % vs 53 % | 0.22 vs 0.17 | yes |
| thirteen-city | B | 5 | 12 | +0.051 | 0.95 vs 0.89 | 51 % vs 90 % ✗ | 0.09 vs 0.09 | no (C3) → **d = 2** (K 11) |
| thirteen-city | C | **5** | 14 | +0.070 | 0.96 vs 0.72 | 82 % vs 41 % | 0.17 vs 0.17 | yes |

For B of the thirteen-city set, d = 8 was run later and would pass C1–C3; it was not a
candidate when the rule was fixed and is reported as a sensitivity result only.

Every candidate with its criteria at full precision:
`results/supplementary_archive/model_selection/dimensionality_rule_diagnostics.csv`.

## Stability
Partition stability: 100 refits of the whole space and K-means on 80 % subsamples (seed
42 + i), median pairwise ARI over the blocks shared by each pair. K stability: the share of
the subsamples in which the K rule repeats its K. Both are in `results/<set>/models.csv`. Every reported K repeatability uses 100 subsamples (for the
thirteen-city morphometric dimensionality check, the original 20 subsamples were extended to 100).

## Assessment records
Construction year: building years before 1850 (Tel Aviv-Yafo), 1700 (Manhattan) or 1200 (Amsterdam, where 1005
codes an unknown year) are treated as missing; a block is eligible with at least two dated buildings covering at
least 50 % of its footprint area, and its value is the median year of its dated buildings. Land use: the native
classes are mapped to seven classes (residential, mixed residential–commercial, commercial–office, industrial,
public–institutional, transport–parking, open or vacant); a block's composition is the footprint-area share of
each class. Composition R²: PERMANOVA on squared Bray–Curtis distances (Bray & Curtis, 1957); dispersion (PERMDISP; Anderson,
2006): distance of each
block to its type centroid in principal-coordinate space, ANOVA F with 199 permutations. Construction-year effect
size: Kruskal–Wallis η²H = (H − k + 1)/(n − k), leaving out types with fewer than three dated blocks. Intervals:
1,000 paired resamples of 500 m grid cells within each city (spatial block bootstrap; Lahiri, 2003), with identical
draws for all representations.

## References

- Achanta, R., Shaji, A., Smith, K., Lucchi, A., Fua, P., & Süsstrunk, S. (2012). SLIC superpixels compared to
  state-of-the-art superpixel methods. *IEEE Transactions on Pattern Analysis and Machine Intelligence, 34*(11),
  2274–2282. https://doi.org/10.1109/TPAMI.2012.120
- Anderson, M. J. (2006). Distance-based tests for homogeneity of multivariate dispersions. *Biometrics, 62*(1),
  245–253. https://doi.org/10.1111/j.1541-0420.2005.00440.x
- Bray, J. R., & Curtis, J. T. (1957). An ordination of the upland forest communities of southern Wisconsin.
  *Ecological Monographs, 27*(4), 325–349. https://doi.org/10.2307/1942268
- Caliński, T., & Harabasz, J. (1974). A dendrite method for cluster analysis. *Communications in Statistics, 3*(1),
  1–27. https://doi.org/10.1080/03610927408827101
- Cramér, H. (1946). *Mathematical methods of statistics*. Princeton University Press.
- Davies, D. L., & Bouldin, D. W. (1979). A cluster separation measure. *IEEE Transactions on Pattern Analysis and
  Machine Intelligence, PAMI-1*(2), 224–227. https://doi.org/10.1109/TPAMI.1979.4766909
- He, K., Sun, J., & Tang, X. (2013). Guided image filtering. *IEEE Transactions on Pattern Analysis and Machine
  Intelligence, 35*(6), 1397–1409. https://doi.org/10.1109/TPAMI.2012.213
- Lahiri, S. N. (2003). *Resampling methods for dependent data*. Springer. https://doi.org/10.1007/978-1-4757-3803-2
- Rousseeuw, P. J. (1987). Silhouettes: A graphical aid to the interpretation and validation of cluster analysis.
  *Journal of Computational and Applied Mathematics, 20*, 53–65. https://doi.org/10.1016/0377-0427(87)90125-7
- Tibshirani, R., Walther, G., & Hastie, T. (2001). Estimating the number of clusters in a data set via the gap
  statistic. *Journal of the Royal Statistical Society Series B: Statistical Methodology, 63*(2), 411–423.
  https://doi.org/10.1111/1467-9868.00293
