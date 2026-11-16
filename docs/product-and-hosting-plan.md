# SentiLingo product and hosting plan

## Product goal

A customer-experience user can enter one message or upload a small CSV, see sentiment by message and in summary, and export results. An evaluator can inspect how the model was selected and what it has actually been tested on. The first connected release supports **Egyptian Arabic only**; English and MSA become selectable after their source and model acceptance work.

## What is connected today

`app/streamlit_app.py` is a seven-view Streamlit application:

The entrypoint handles configuration and navigation. `app/pages.py` renders the screens, `app/csv_io.py` owns CSV validation and export, and `src/product_model.py` owns the frozen dataset and prediction contract. The baseline comparison script reuses the same feature and classifier builders so the deployed candidate matches the measured candidate.

| View | Current behavior | Final capstone target |
|---|---|---|
| Overview | Explains the current Egyptian release and its evidence | At-a-glance product status and three-language coverage |
| Analyze Text | Predicts one Egyptian Arabic message; shows label and uncalibrated model probability | Select English, MSA, or Egyptian Arabic and use the accepted model for each |
| Analyze CSV | UTF-8 CSV upload, text-column selection, row validation, batch prediction | Same workflow for all supported varieties; show chosen or detected variety per row once validated |
| Results | Session-only counts, filters, and enriched CSV download | Summary visuals and per-language breakdown without saving customer messages |
| Model Performance | Egyptian validation class metrics and confusion matrix | Clearly separated validation and final Test evidence for all three varieties |
| Experiment Evidence | Read-only file evidence: data version, checksum, model, metric | Read from a small experiment/model registry after its schema is implemented |
| Help & Limits | Labels, format, privacy, and current model limits | Keep this updated for the selected release |

The interface does not imply that English or MSA works before their models are accepted. It also does not display final Test results that do not exist.

## Current data flow

```text
Frozen Egyptian v1 CSV + manifest
        ↓ checksum check
Train rows → TF-IDF + Logistic Regression → cached prediction object
                                                  ↓
User text / uploaded CSV → validation → prediction → session results / CSV export

Tracked validation evidence JSON → Model Performance and Experiment Evidence
```

The current model is fitted from the 315 frozen Train records when the app starts, then cached. Validation chose this configuration; neither Validation nor Test is used to fit the product model. This keeps the small baseline deployable from the repository without a binary model file. For the final larger model, training should happen offline and the app should load a versioned artifact instead of retraining at startup.

## Database boundary

The first connected release needs no database. Session results stay in memory and disappear when the session ends. The later SQLite registry, if implemented, will store dataset and model versions, experiment settings, metrics, and artifact references. It will not store uploaded customer messages or prediction history. Replacing the file evidence with a registry should not change the text/CSV prediction screens.

## Hosting options

| Option | Fit for this project | Main consequence |
|---|---|---|
| **A. Streamlit Community Cloud (recommended for the current baseline)** | Direct GitHub deployment of the existing Streamlit code; no container work for this small CPU model | Limited shared resources; a large XLM-R model may need a different inference host. Apps may sleep after inactivity. |
| **B. Hugging Face Spaces with Docker** | Natural home for an ML portfolio demo and larger model artifacts | Streamlit requires the Docker SDK, and current Hugging Face documentation says compute Spaces require a paid plan or subscription. |
| **C. Azure App Service** | Useful if an instructor explicitly requires Azure or the project later needs a managed service | Adds deployment configuration, cost, and operational work close to the presentation deadline. |

Sources: [Streamlit Community Cloud deployment](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy), [Streamlit resource limits](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app), [Hugging Face Streamlit Spaces](https://huggingface.co/docs/hub/main/spaces-sdks-streamlit), [Hugging Face Spaces hardware and pricing](https://huggingface.co/docs/hub/spaces-overview), [Azure Python App Service](https://learn.microsoft.com/en-us/azure/app-service/containers/how-to-configure-python).

## Recommended deployment sequence

1. Run and review the app locally. The repository root command is `python -m streamlit run app/streamlit_app.py` after installing `requirements.txt` in a Python 3.14 environment.
2. Confirm the public reuse terms for the Egyptian synthetic dataset. The app currently needs `egyptian_v1.csv` and its manifest in the deployed repository; no raw third-party English or MSA files belong there.
3. After the repository owner commits and pushes the app, data release, and requirements, connect `AhmedMoenes/SentiLingo` in Streamlit Community Cloud. Set the entrypoint to `app/streamlit_app.py` and choose Python 3.14 in Advanced settings.
4. Test the public URL with a sample message and CSV. Check Arabic layout, exported CSV, app logs, memory, and cold start. Add that URL to the README, CV project entry, and presentation.
5. Keep a local offline copy for the December 4 presentation. If the final XLM-R model exceeds the hosted service's practical resources, host the validated classical model with an explicit model-version label and demonstrate XLM-R locally or on a suitable separate service.

On a hosted app, input is sent to the hosting provider for processing. The public demo should use sample or authorised text, not private customer records. Secrets are not needed for the current release; if added later, use the host's secrets manager rather than committing them.
