# Annotation Tools

Tools for labelling sign language video, from single class labels to time-aligned glosses and translations.

## General-purpose sign language annotation

| Tool | What it does | Link |
|---|---|---|
| **ELAN** | Free desktop tool for time-aligned, multi-tier annotation of audio and video, widely used for sign language corpora (glosses, translations, separate tiers for each hand). | [archive.mpi.nl/tla/elan](https://archive.mpi.nl/tla/elan) |

References: Wittenburg et al. (2006), [ELAN: a Professional Framework for Multimodality Research](https://aclanthology.org/L06-1082/), LREC 2006; Crasborn & Sloetjes (2008), *Enhanced ELAN Functionality for Sign Language Corpora*, LREC Workshop on the Representation and Processing of Sign Languages.

## Tools built for African languages

| Tool | What it does | Link |
|---|---|---|
| **AfriAnnotate** | Describes itself as an annotation platform for African language and media data. We found no published description of it, or of support for sign language video, so its fit for sign language corpora is still to be tested. | [annotate.waraka.ai](https://annotate.waraka.ai) |

## Notation systems

| System | Use in African sign language work |
|---|---|
| **HamNoSys** (Hamburg Notation System) | Used by the Kenyan AI4KSL project to transcribe about 4,000 Kenyan Sign Language words ([Wanzare et al., 2023](https://doi.org/10.52968/15069208)). |

## What the systematic mapping found

Only five of the 48 dataset papers in our [systematic mapping](../systematic-mapping/README.md) name their annotation tool: three used LabelImg for bounding boxes (Kolawole et al., 2022; Okorie et al., 2025; Benarous et al., 2025) and two used ELAN to segment videos and align glosses or sentences (Wanzare et al., 2023, AI4KSL; Ahene et al., 2026, SignTalk-Gh). The Kenyan team also used ELAN for the later KSL word-based pose dataset (Maina et al., 2025), and almost all label data only at the level of the sign class. Naming the tool and the annotation scheme, and releasing the annotation files with the videos, makes labels easier to check, correct and extend.

To add a tool, open a pull request following [CONTRIBUTING.md](../CONTRIBUTING.md).
