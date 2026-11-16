# SentiLingo — Multilingual Customer Sentiment Analysis Platform

> DEPI (Digital Egypt Pioneers Initiative) Round 5 · Microsoft Machine Learning track · Graduation project

SentiLingo is a five-week capstone project that will classify customer feedback written in **English**, **Modern Standard Arabic (MSA)**, and **Egyptian Arabic** as **Negative**, **Neutral**, or **Positive**. The project compares credible classical text-classification baselines with a multilingual Transformer and delivers a local Streamlit demonstration.

| | |
|---|---|
| **Current status** | Egyptian synthetic dataset v1 frozen; first Egyptian-only Streamlit demo wired to the validation-leading baseline |
| **Planning date** | 2 November 2026 |
| **Final presentation** | 4 December 2026 |
| **Repository** | https://github.com/AhmedMoenes/SentiLingo |
| **Documentation** | [Project documentation PDF](docs/SentiLingo_Project_Documentation_Parts_1-5.pdf) |
| **Presentation package** | [Concept presentation, editable deck, and illustration video](presentation/README.md) |
| **Dataset register** | [Selected sources, acceptance checks, and ownership](docs/dataset-source-register.md) |
| **Egyptian dataset card** | [Dataset v1, provenance, checks, and limitations](data/egyptian-arabic-gold/README.md) |
| **First baseline report** | [Egyptian validation results and interpretation](docs/egyptian-baseline-v1.md) |
| **Product and hosting plan** | [Current screens, final target, and deployment options](docs/product-and-hosting-plan.md) |

## Problem statement

Companies receive customer feedback through reviews, surveys, support channels, and social media. Manually categorising multilingual feedback is slow and inconsistent. SentiLingo will provide a reproducible sentiment-analysis workflow for English, MSA, and Egyptian Arabic, while reporting results separately for each language variety.

## Approved scope

| Area | Current decision |
|---|---|
| Languages | English, MSA, and Egyptian Arabic |
| Labels | Negative, Neutral, and Positive |
| Classical comparison | Dummy classifier, Multinomial Naive Bayes, Logistic Regression, and Linear SVM |
| Text representations | Word TF-IDF, character TF-IDF, and their combination |
| Required advanced model | XLM-R Base |
| Controlled comparisons | MARBERT if the core schedule is healthy; BiLSTM only if required by the instructor |
| Model-selection metric | Mean of the per-language macro-F1 scores on validation data |
| Final evaluation | One evaluation on the frozen test set after the full configuration is locked |
| User interface | Multi-page local Streamlit dashboard with text, CSV, analytics, evaluation and experiment-registry views |
| Deployment | Local-first; FastAPI, Docker, and Azure are stretch goals |
| Compute | Local CPU for data/classical work, RTX 4050 for smoke tests and inference, hosted GPU for main Transformer runs |

Franco-Arabic and other Arabic dialects are outside the core release. Mixed Arabic-English text may be inspected as an edge case, but performance outside the three supported varieties will not be claimed.

## Five-week delivery plan

| Week | Dates | Required outcome |
|---|---|---|
| Week 1 | 2–8 Nov | Approved planning package, dataset sources, licences, label mapping, common schema, and sample audit |
| Week 2 | 9–15 Nov | Dataset v1, frozen splits, data card, preprocessing, and classical baselines |
| Week 3 | 16–22 Nov | XLM-R trained and evaluated on validation data; optional comparison attempted only if safe |
| Week 4 | 23–29 Nov | Model locked, frozen-test evaluation, error analysis, and reliable local Streamlit demo |
| Week 5 | 30 Nov–4 Dec | Documentation, model card, presentation PDF, video demonstration, rehearsal, and delivery |

## Deliverables

- [x] Project Planning
- [x] Stakeholder Analysis and role-based RACI
- [x] Database Design - minimal experiment and model registry
- [x] UI/UX Design - multi-page dashboard information architecture and wireframes
- [ ] Complete English and MSA source acceptance and the three-language data card
- [ ] Complete unified preprocessing and frozen train/validation/test splits for all three varieties
- [x] Freeze the reviewed Egyptian synthetic dataset v1 and document its provenance
- [x] Run Egyptian-only dummy, Naive Bayes, Logistic Regression, and Linear SVM validation baselines
- [ ] XLM-R advanced model and controlled optional comparison
- [ ] Validation leaderboard and final test report
- [ ] Error analysis and representative predictions
- [ ] Complete three-language Streamlit application and clean-environment test (Egyptian-only slice wired)
- [ ] README, model card, final documentation, presentation PDF, and video demonstration

## Planned repository structure

```text
.
├── app/            # Streamlit interface
├── data/           # Source register, download instructions, schema and data card
├── docs/           # Planning, design, reports, presentation material and meeting records
├── notebooks/      # Exploration and controlled experiments
├── src/            # Reusable data, feature, model and evaluation modules
└── tests/          # Automated checks for preprocessing, data leakage and prediction behaviour
```

The Egyptian dataset freeze, first baseline, and an Egyptian-only Streamlit product slice are implemented. The full multilingual training pipeline and final application are still planned.

## Run the current demo

Create a Python 3.14 environment, install `requirements.txt`, then run from the repository root:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app/streamlit_app.py
```

The app fits the selected small baseline from the frozen Egyptian Train split at startup and caches it. It uses no database and stores uploaded results only in the current session. English and MSA predictions are not available yet. See the [product and hosting plan](docs/product-and-hosting-plan.md) before deploying publicly.

The code is divided by purpose: `src/product_model.py` owns frozen-data checks and prediction; `src/train_egyptian_baselines.py` compares models; `app/csv_io.py` validates and exports batches; `app/pages.py` renders screens; and `app/streamlit_app.py` starts the app. Run the focused checks with `python -m unittest discover -s tests -v`.

## Working rules

- Raw third-party datasets, credentials, model weights, and generated experiment artefacts are not committed.
- Every dataset must have a recorded source, licence, intended use, and label-mapping decision.
- All models use the same frozen data splits and comparable evaluation policy.
- Validation data selects models and hyperparameters; the test set is evaluated once after locking the configuration.
- Reported results must identify the data version, model configuration, seed, hardware, duration, and metric definitions.
- Optional features are stopped when they threaten the core demonstration, documentation, or rehearsal.

## Rebuilding the documentation PDF

The documentation is generated from the HTML sources in `docs/source/parts/`. Team names, dates, tasks, and milestones are stored in `docs/source/project.json`.

```bash
python docs/source/build_pdf.py
```

The build script uses Google Chrome or Microsoft Edge in headless mode and PyMuPDF to generate the PDF and resolve its table of contents.

## Current limitations

- The Egyptian-only validation result is from synthetic, AI-drafted text reviewed by one project owner. It is not an estimate of real customer-feedback performance.
- English licence evidence, MSA acceptance, and a unified three-language dataset and evaluation remain incomplete.
- The Egyptian Test split is reserved and has not been evaluated.
- The exact submission deadline, and whether Azure or BiLSTM is mandatory, still require instructor confirmation.
- Performance claims will not be made until reproducible evaluation results exist.

## Acknowledgements

Built as a graduation project for the Digital Egypt Pioneers Initiative, Ministry of Communications and Information Technology, Egypt.
