# Contributing to Open African Sign Language Resources

Thank you for contributing!

We welcome contributions from researchers, students, developers, linguists, Deaf community members, and organisations.

## What You Can Contribute

- Research papers and publications
- African sign-language datasets
- Open-source tools and software
- Research groups and laboratories
- Benchmarks and evaluation resources
- Research opportunities and initiatives

## Contribution Guidelines

1. Ensure that the information is accurate and verifiable.
2. Provide the original publication or official resource URL.
3. Include the country and sign language where known.
4. Do not upload private or restricted videos or personal data.
5. Respect the original dataset licence and access conditions.
6. Check that the resource has not already been added.

## How to Contribute

### Papers and datasets

Papers and datasets live in CSV files under `data/` ([`countries.csv`](data/countries.csv), [`datasets.csv`](data/datasets.csv), [`papers.csv`](data/papers.csv)). The pages in `papers/` and `datasets/` are generated from them, so **edit the CSV, not the Markdown**.

1. Fork this repository and create a new branch.
2. Add a row to [`data/papers.csv`](data/papers.csv) or [`data/datasets.csv`](data/datasets.csv). The fields are explained in [`templates/paper-template.md`](templates/paper-template.md) and [`templates/dataset-template.md`](templates/dataset-template.md).
3. If the country is new, add it to [`data/countries.csv`](data/countries.csv) first.
4. Run `python scripts/build.py` from the repository root to regenerate the pages (Python 3, no extra packages).
5. Commit both the CSV change and the regenerated Markdown, and open a pull request.

If you cannot run Python, open a pull request with only the CSV change, or open an issue with the details, and a maintainer will regenerate the pages.

### Tools, research groups and opportunities

Edit the relevant Markdown file in `tools/`, `research-groups/` or `opportunities/` directly, then open a pull request.

Thank you for helping improve access to African sign-language research!
