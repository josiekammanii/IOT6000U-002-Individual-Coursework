# IOT6000U-002-Location-Intelligence-for-Independent-Restaurants
**Research question:** How can machine learning help independent London restaurateurs choose where to open?

An open-data, explainable location-scoring prototype that uses **unsupervised machine learning** to shortlist London postcode districts for independent restaurant openings.

Developed for **IOT6000U Digital Innovation and Product Development** (Queen Mary University of London).
- Assessment 001: concept and baseline prototype
- Assessment 002: proof-of-concept development (in progress)
  ---

  ## Table of contents

  1. [The Problem](#the-problem)
  2. [The Solution](#the-solution)
  3. [Project Status](#project-status)
  4. [Data Sources](#data-sources)
  5. [Method](#method)
  6. [Baseline Results(001)](#baseline-results-001)
  7. [Repository Structure](#repository-structure)
  8. [Getting Started](#getting-started)
  9. [Limitations](#limitations)
  10. [Roadmap](#roadmap)
  11. [Privacy and Data Protection](#privacy-and-data-protection)
  12. [Use of Generative AI](#use-of-generative-ai)
  13.[References](#references)




## The Problem
- Independent restaurateurs often choose sites by **instinct**, while chains pay for specialist location analysis.

- Existing site-selection tools are built for **large retailers** and are priced accordingly.

- There are **no ready-made success labels**. Proving whether a location "worked" takes years of survival data.

- Location decisions are **costly and hard to reverse** (Yee, Ting and Ho, 2019). Location and size are linked to restaurant survival (Parsa et al., 2011).

 

## The Solution
A low-cost location-scoring tool that combines two unsupervised models with a transparent rule:

| Component | Purpose |
|---|---|
| **Isolation Forest** (Liu, Ting and Zhou, 2008) | Ranks districts by how unusual their profile is |

| **DBSCAN** (Ester et al., 1996) | Groups similar districts and flags outliers as noise |

| **Shortlist rule** | Keeps districts with fewer restaurants, lower prices and higher hygiene ratings than the median |

 

**Why unsupervised?** No reliable labelled data exists on which locations succeed, so the tool finds patterns and outliers without needing labels.

 

## Project Status
| Version | Description | Status |

|---|---|---|

| `v1.0` (001 baseline) | Original notebook: DBSCAN, Isolation Forest, shortlist | ✅ Complete |

| `v2.0` (002 PoC) | Rent proxy, improved clustering, explainability, privacy controls, user interface | 🚧 In progress |

Progress is tracked on the [project board]([link to your GitHub Projects board]).

 

## Data Sources
| Dataset | Publisher | Used for | Licence |

|---|---|---|---|

| [Food Hygiene Rating Scheme open data](https://ratings.food.gov.uk/open-data) | Food Standards Agency | Restaurant counts and average hygiene rating per district | [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) |

| [Price Paid Data](https://www.gov.uk/government/statistical-data-sets/price-paid-data-downloads) | HM Land Registry | Median property sale price per district (cost proxy) | [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) |

| [Non-domestic rating list]([link to the VOA dataset page]) *(planned, 002)* | Valuation Office Agency | Rateable value as a closer proxy for rent | [confirm licence] |

 

**Scope:** 70 London postcode districts across 7 boroughs: [list boroughs].

 

Raw data files are **not** committed to this repository (see `.gitignore`). Download instructions are in [`DATA_SOURCES.md`](DATA_SOURCES.md).

 

## Method

 

```

Raw data -> Clean -> Remove personal data -> Aggregate to district -> Feature engineering -> Scale -> Models -> Shortlist

```

 

1. **Features (per district):** restaurant count, average hygiene rating, log of median sale price. All are standardised.

2. **DBSCAN:** Eps chosen from the k-distance graph (Eps = 0.8). A sensitivity check was run across a range of Eps values.

3. **Isolation Forest:** run across **20 random seeds** to test whether rankings are stable.

4. **Shortlist rule:** districts below the median for restaurant count and price, and above the median for hygiene rating.

5. **Pre-set success tests:** criteria for the ranking and the clustering were defined *before* running the models.

 

## Baseline Results (001)

 

| Output | Result |

|---|---|

| Feature matrix | 70 districts × 5 columns: [list columns] |

| DBSCAN (Eps 0.8) | 1 dense group of 52 districts; 18 flagged as noise |

| Isolation Forest stability | 7 districts in the top 10 in 20/20 seeds; 3 more in 14–17 seeds |

| Shortlist | 12 districts |

| Pre-set tests | Ranking: **passed**. Clustering: **inconclusive** |

 

![Baseline results]([path/to/results_chart.png])

 

## Repository Structure

```

├── notebooks/

│   └── 001_baseline.ipynb     # Original Assessment 001 notebook (unchanged)

├── src/                       # Refactored pipeline code (002)

├── data/

│   ├── raw/                   # Downloaded source data (git-ignored)

│   └── processed/             # Aggregated, district-level data only

├── evidence/                  # Screenshots for the 002 report

├── tests/                     # Unit tests (002)

├── DATA_SOURCES.md            # Download steps and licence terms

├── GENAI_LOG.md               # Record of Generative AI use

├── requirements.txt

├── .gitignore

└── README.md

```

 

## Getting Started

**Requirements:** Python [3.x]. Libraries: [pandas, numpy, scikit-learn, matplotlib; confirm against your notebook].

 

```bash

git clone [your-repo-url]

cd [repo-name]

pip install -r requirements.txt

```

 

1. Download the datasets listed in `DATA_SOURCES.md` into `data/raw/`.

2. Open `notebooks/001_baseline.ipynb` and run all cells.

 

[Optional: add a Google Colab link here.]

 

## Limitations

- **Small sample:** 70 districts in 7 boroughs, which limits generalisability.

- **Cost proxy:** residential sale prices stand in for commercial rent.

- **Clustering:** DBSCAN found only one dense group, so the clustering test was inconclusive.

- **No survival validation:** results have not yet been tested against real restaurant openings and closures.

- **Missing factors:** the tool cannot capture owner capability, which also affects survival (Markoski et al., [year]).

 

## Roadmap
- [ ] Refactor the notebook into a reproducible pipeline

- [ ] Remove personal data before aggregation

- [ ] Add rateable value as a rent proxy

- [ ] Test HDBSCAN to address the inconclusive clustering result

- [ ] Add DIFFI feature importance to explain Isolation Forest scores (Carletti, Terzi and Susto, 2023)

- [ ] Input validation and dataset checksums

- [ ] Simple user interface (map, shortlist, explanations)

- [ ] Survival-proxy feasibility check

- [ ] Pilot with 3 independent restaurant owners

 

**Future work (beyond module scope):** more boroughs, footfall data, full survival-based validation.

 

## Privacy and Data Protection
- Only **open, publicly licensed** datasets are used.

- Source records can include business names and addresses, and some may relate to identifiable sole traders. These fields are **removed before aggregation**. Only **district-level** outputs are stored or published.

- Raw data, credentials and API keys are excluded via `.gitignore` and environment variables.

- The approach follows the UK GDPR principle of **data minimisation** ([ICO guidance](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/)).

- Any pilot participant feedback is collected with consent and stored **anonymised**.


## Use of Generative AI
Generative AI was used in this project as permitted by the module's GREEN AI category. All outputs were reviewed, tested and understood before use.
 

| Tool | Used for |

|---|---|

| [e.g. ChatGPT / Claude / GitHub Copilot] | [e.g. debugging, code comments, planning, README drafting] |

 

A full prompt log, including how each output was verified, is in [`GENAI_LOG.md`](GENAI_LOG.md).

 

## References
*[Generate these from Zotero in Harvard style. Do not copy them from AI output. Minimum list: Carletti, Terzi and Susto (2023); Ester et al. (1996); Liu, Ting and Zhou (2008); Markoski et al.; Parsa et al. (2011); Yee, Ting and Ho (2019).]*
