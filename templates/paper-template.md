# Paper Template

Add each paper as one row in [`data/papers.csv`](../data/papers.csv), then run `python scripts/build.py`.

| Column | What to write | Example |
|--------|---------------|---------|
| `country` | Country slug from [`data/countries.csv`](../data/countries.csv). Use `other-countries` for regional or pan-African work. | `nigeria` |
| `year` | Publication year, or `—` if unknown | `2022` |
| `authors` | All authors as written on the paper, separated by `;`. Use `et al.` as the last item only if the full list is unavailable. | `Steven Kolawole; Opeyemi Osakuade; Nayan Saxena; B. Olorisade` |
| `title` | Full title as published | `Sign-to-Speech Model for Sign Language Understanding: A Case Study of Nigerian Sign Language` |
| `venue` | Journal, conference, or institution for theses | `IJCAI 2022` |
| `type` | `Paper` or `Thesis` | `Paper` |
| `topics` | One or more codes separated by `;` (see below) | `REC;DAT` |
| `url` | DOI link (preferred), publisher page, repository or preprint. Leave empty if there is no public link, and the page will link to a Google Scholar search instead. | `https://doi.org/10.24963/ijcai.2022/855` |
| `status` | `verified` once authors, title, venue and year have been checked against the paper or publisher page. Use `unverified` for anything that hasn't been checked: these rows stay in the CSV but are not published. | `verified` |

## Topic codes

| Code | Topic |
|------|-------|
| `REC` | Sign language recognition (isolated, continuous, fingerspelling) |
| `TRA` | Sign language translation (sign-to-text/speech, text-to-sign) |
| `DAT` | Introduces or benchmarks a dataset |
| `LIN` | Linguistics, documentation, lexicography, annotation, interpreting |
| `SUR` | Survey, review or overview |
| `PRO` | Sign language production, avatars, animation |

## Checklist

- [ ] The paper is about an African sign language or African signing communities.
- [ ] The link points to a public page, not a private copy such as a personal Google Drive.
- [ ] The paper is not already listed. Search `data/papers.csv` first.
