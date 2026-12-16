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
| [`search/queries_all.csv`](search/queries_all.csv) | Every query as a Boolean string, with its ID |
| [`search/search_log.csv`](search/search_log.csv) | Each query run: database, date, number of hits reported and saved |
| [`screening/decisions_R1.csv`](screening/decisions_R1.csv), [`screening/decisions_R2.csv`](screening/decisions_R2.csv) | The two reviewers' independent, blinded title and abstract decisions (696 records each), with exclusion codes |
| [`screening/screening_consensus.csv`](screening/screening_consensus.csv) | Both decisions merged, with agreement status per record |
| [`screening/conflicts_for_R3.csv`](screening/conflicts_for_R3.csv) | The two records the reviewers disagreed on, sent to the third reviewer |
| [`screening/screening_flow.csv`](screening/screening_flow.csv) | Counts at each screening step and by exclusion code, before the third reviewer's decision |
| [`screening/agreement.py`](screening/agreement.py) | Recomputes percent agreement and Cohen's kappa from the two decision files (needs only pandas) |
| [`data/extraction_sheet_final.csv`](data/extraction_sheet_final.csv) / [`.xlsx`](data/extraction_sheet_final.xlsx) | The 48 included papers with every extracted field and the documentation scores (R1–R8) |
| [`data/excluded_at_fulltext.csv`](data/excluded_at_fulltext.csv) | Papers excluded at the full-text stage after extraction began, with the reason |
| [`data/accuracy_coded.csv`](data/accuracy_coded.csv) | Best reported accuracy and data split (`RS` random split or k-fold, `NR` not reported, `SI` signer-independent) |
| `figures/` | All figures as PDF (for LaTeX) and PNG: [fig1_coverage_map](figures/fig1_coverage_map.png), [fig2_datasets_per_year](figures/fig2_datasets_per_year.png), [fig3_dataset_scale](figures/fig3_dataset_scale.png), [fig4_documentation](figures/fig4_documentation.png), [figA1_documentation_by_access](figures/figA1_documentation_by_access.png), [figA2_model_families](figures/figA2_model_families.png) |

Reported results for every dataset are also listed in [`../tools/benchmarks.md`](../tools/benchmarks.md).

## Screening agreement

Two reviewers (R1, R2) screened all 696 titles and abstracts independently in a blinded interface. Running `python screening/agreement.py` gives:

| | R2 include | R2 exclude |
|---|---|---|
| **R1 include** | 85 | 1 |
| **R1 exclude** | 1 | 609 |

Percent agreement 99.71% (694/696), Cohen's kappa 0.9867. The two disagreements (SC-0064 and SC-0650) went to a third reviewer, who excluded both, so 85 records went on to full-text review and 611 were excluded. The same calculation is in section 6b of `notebooks/01_search_and_screening.ipynb`.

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
