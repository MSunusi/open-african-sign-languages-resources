# Dataset Template

Add each dataset as one row in [`data/datasets.csv`](../data/datasets.csv), then run `python scripts/build.py`.

| Column | What to write | Example |
|--------|---------------|---------|
| `country` | Country slug from [`data/countries.csv`](../data/countries.csv). Use `other-countries` for regional or multi-country datasets. | `ghana` |
| `name` | Dataset name | `Ghanaian Sign Language Lexicon` |
| `year` | Release year, or `—` if unknown | `2021` |
| `task` | What it is used for | `Isolated sign recognition` |
| `modality` | RGB video, images, keypoints, depth, glove sensors, avatar/synthetic, … | `Sign videos + OpenPose keypoints` |
| `size` | Videos/images, signs/classes, signers, hours | `1,200+ signs` |
| `access` | Open / Gated / Restricted / On request, plus the licence if known | `Open` |
| `links` | `Label\|URL` pairs separated by `;`. The first link is used in the summary table. | `Zenodo\|https://zenodo.org/records/4533753; Hugging Face mirror\|https://huggingface.co/...` |
| `citation` | Full citation, with DOI if available | `Fragkiadakis, M., Nyst, V., & Nyarko, M. (2021). ...` |
| `notes` | Optional: collection setting, known issues, related versions | |

## Checklist

- [ ] The sign language and country are stated.
- [ ] The link points to the original source, not a re-upload, unless the original is unavailable.
- [ ] Licence and access conditions are stated. Write "See source" if they are unknown.
- [ ] The dataset is not already listed. Search `data/datasets.csv` first.
- [ ] No videos, images or personal data are uploaded to this repository.
