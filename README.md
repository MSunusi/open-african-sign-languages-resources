# Open African Sign Language Resources

An open, community-driven collection of research papers, datasets, tools, benchmarks, and other resources relating to African sign languages.

## About

African sign languages are represented across diverse linguistic and cultural communities. However, research publications, datasets, tools, and other resources are often distributed across different platforms and institutions.

**Open African Sign Language Resources** aims to improve the discoverability and accessibility of these resources through a central, community-maintained repository.

<!-- stats:start -->
**47 datasets** and **100 papers** covering **19 countries** plus regional and pan-African work.
<!-- stats:end -->

## What You Can Find Here

- Research papers and academic publications
- African sign-language datasets and benchmarks
- Sign-language recognition and translation research
- Linguistic studies and annotation resources
- Open-source tools and software
- Research groups and laboratories
- Relevant research opportunities and initiatives

## Browse the Resources

| Section | Contents |
|---------|----------|
| [Datasets](datasets/README.md) | Sign-language datasets, corpora and lexicons, organised by country |
| [Papers](papers/README.md) | Research papers and theses, organised by country and by topic (recognition, translation, datasets, linguistics, surveys, production) |
| Tools | [Annotation tools](tools/annotation-tools.md) and [benchmarks](tools/benchmarks.md) |
| [Systematic mapping](systematic-mapping/README.md) | Search, screening, extraction sheet and figure code of the paper |
| [Research groups](research-groups/research-labs.md) | Labs and initiatives working on African sign languages |
| [Opportunities](opportunities/opportunities.md) | Funding, fellowships, workshops and calls |

## Systematic Mapping (Paper)

The [`systematic-mapping/`](systematic-mapping/README.md) folder contains the search, screening, extraction sheet and figure code of our systematic mapping of RGB image and video datasets for African sign languages (48 datasets from 16 countries, 2015–2026). The paper covers only peer-reviewed journal and conference papers that introduce a dataset; this repository as a whole also lists theses, preprints, linguistic studies, tools and other resources.

## Contributing

We welcome contributions from researchers, students, developers, linguists, Deaf community members, and organisations.

You can contribute by:

- Adding a research paper.
- Documenting a dataset.
- Sharing an open-source tool.
- Adding a research group or initiative.
- Correcting existing information.

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting contributions.

## How This Repository Is Organised

Datasets and papers are stored as data in `data/` ([`countries.csv`](data/countries.csv), [`datasets.csv`](data/datasets.csv), [`papers.csv`](data/papers.csv)). The Markdown pages in `datasets/` and `papers/` are generated from these files by [`scripts/build.py`](scripts/build.py), so every country page and topic list stays consistent.

```
data/        CSV source files (edit these)
datasets/    generated dataset pages, one per country
papers/      generated paper pages, one per country and one per topic
scripts/     build script (Python standard library only)
templates/   field guides for new entries, and data-collection templates (draft)
```

## Scope

This repository focuses on sign-language research and resources associated with African countries and communities. Resources should include verifiable references and appropriate documentation.

## Responsible Data Sharing

If you are collecting a new dataset, the [data collection templates](templates/data-collection/README.md) (draft, under Deaf community review) give a signer sheet, a video sheet and a datasheet to publish with the data.


Please do not upload copyrighted, private, or restricted sign-language videos or personal data without appropriate authorisation. Link to the original dataset source and respect its licence and access conditions.

## Licence

Repository documentation and original contributions will be distributed under the licence specified in this repository. Third-party resources retain their original licences.
