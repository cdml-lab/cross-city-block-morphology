# Dashboard (v1.0.0)

`index.html` is the study's dashboard: every block of both city sets (7,556 blocks;
42,470 sampling units), the pooled models of the three classifications (the article's
primary framework) and the supplementary city models, and building heights, floors, coverage (GSI) and intensity (FSI), in 3D.

- View in the browser: https://cdml-lab.github.io/cross-city-block-morphology/
- View in the browser, anonymised copy for peer review: https://anonymous.4open.science/w/crosscityblockmorphology/
- Download the current file: https://github.com/cdml-lab/cross-city-block-morphology/blob/main/docs/index.html
- Download the archived file of release v1.0.0: https://www.github.com/cdml-lab/cross-city-block-morphology/releases/download/v1.0.0/block-morphology-studio.html

Controls: **View** (by city, or the three classifications side by side), **Cities**,
**Classification scope** (per city (supplementary); 3 cities (pooled); 13 cities (pooled)), **Colour by**, background map and layers. "How it works" explains
the models. Tel Aviv-Yafo, Manhattan and Amsterdam show the blocks of the three-city set
in the per-city and 3 cities scopes and those of the thirteen-city set in the 13 cities
scope.

Requirements:
- **Internet:** the maps load deck.gl 9.0.35 (unpkg.com) and the background maps from
  their providers.
- **WebGL 2** and a current Chrome, Edge, Firefox or Safari (the page unpacks its data
  with `DecompressionStream`).
- One file, 41 MB. Each city is stored compressed and unpacked when it is first shown.

In the pooled scopes, types carry the codes of the article ("C4 · Fine-grain mid-rise blocks"; thirteen-city
combined U1–U14) with legends in type order and the article's colours (`results/type_numbering.csv`); the
per-city scope shows each city's own model (supplementary). Every block label in the page equals
`results/<set>/assignments.csv` (computational ids). Not included:
construction years and building-level detector classes.
