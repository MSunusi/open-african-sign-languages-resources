# Systematic mapping: RGB image and video datasets for African sign languages (2015–2026)

This folder holds everything behind the paper *A Comprehensive Survey of African Sign Languages: Datasets, Resources, Challenges, and the Way Forward*: the search, the screening, the extraction sheet and the code for every figure.

## Scope of the paper and of this repository

The paper is a systematic mapping that follows PRISMA-ScR. It includes only **peer-reviewed journal and conference papers** that **introduce** an RGB image or video dataset for an African sign language: **48 papers describing 48 datasets from 16 countries**.

The rest of this repository is wider. It also lists theses, preprints, papers that reuse existing datasets, linguistic studies, tools and research groups, so that everything about African sign languages can be found in one place. See [`../papers/`](../papers/README.md) and [`../datasets/`](../datasets/README.md).

## Contents

| Path | What it is |
|---|---|
| [`notebooks/01_search_and_screening.ipynb`](notebooks/01_search_and_screening.ipynb) | Semantic Scholar and ACL Anthology searches, deduplication, the blinded screening dashboard and the final screening decisions |
| [`notebooks/02_figures.ipynb`](notebooks/02_figures.ipynb) | Rebuilds every figure in the paper from the extraction sheet; also saves `all_figures.pdf` and a zip for Overleaf |
| [`search/keywords.py`](search/keywords.py) | The keyword groups used for every query |
| [`search/search_queries_semantic_scholar.txt`](search/search_queries_semantic_scholar.txt) | The 51 Semantic Scholar queries, one per line |
| [`data/extraction_sheet_final.csv`](data/extraction_sheet_final.csv) / [`.xlsx`](data/extraction_sheet_final.xlsx) | The 48 included papers with every extracted field and the documentation scores (R1–R8) |
| [`data/excluded_at_fulltext.csv`](data/excluded_at_fulltext.csv) | Papers excluded at the full-text stage after extraction began, with the reason |
| [`data/accuracy_coded.csv`](data/accuracy_coded.csv) | Best reported accuracy and data split (`RS` random split or k-fold, `NR` not reported, `SI` signer-independent) |
| `figures/` | All figures as PDF (for LaTeX) and PNG: [fig1_coverage_map](figures/fig1_coverage_map.png), [fig2_datasets_per_year](figures/fig2_datasets_per_year.png), [fig3_dataset_scale](figures/fig3_dataset_scale.png), [fig4_documentation](figures/fig4_documentation.png), [figA1_documentation_by_access](figures/figA1_documentation_by_access.png), [figA2_model_families](figures/figA2_model_families.png) |

Reported results for every dataset are also listed in [`../tools/benchmarks.md`](../tools/benchmarks.md).

## Documentation rubric

Each dataset is scored 0 (not reported), 1 (partly) or 2 (fully) on eight items, for a total out of 16:
R1 signer consent, R2 licence, R3 recording protocol, R4 signer demographics, R5 annotation process, R6 versioning, R7 access route, R8 limitations stated.

## Running the notebooks

```
conda create -n afsl -c conda-forge python=3.11 pandas numpy matplotlib geopandas jupyterlab openpyxl
conda activate afsl
cd systematic-mapping/notebooks
jupyter lab
```

`02_figures.ipynb` runs as it is. `01_search_and_screening.ipynb` was run in Google Colab; to repeat the search you need your own Semantic Scholar API key, stored as the environment variable `S2_API_KEY` or a Colab Secret (never in the notebook).

## Citation

Please cite the paper and this repository (see [`../CITATION.cff`](../CITATION.cff)).
