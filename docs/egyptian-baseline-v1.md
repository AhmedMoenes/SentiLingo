# Egyptian Arabic baseline v1: validation report

## Scope and method

This is the first **Egyptian-only** experiment on the 450-record, AI-drafted and owner-reviewed synthetic dataset v1. It is a learning baseline, not the final three-language result or an estimate of performance on real customer feedback.

- Frozen input: `data/egyptian-arabic-gold/egyptian_v1.csv`, SHA-256 `921356850105dc37ef0b07cdcf18e9d20c8fa2e9f360cca29023aeeb2e425ce0`.
- Train: 315 records (105 per class). Validation: 63 (21 per class). Test: 72 reserved and not read for model fitting or scoring.
- Selection metric: macro-F1 across Negative, Neutral, and Positive on Egyptian Validation.
- Features: word TF-IDF (1–2 grams), character TF-IDF (2–5 grams), and their combination. TF-IDF is fitted inside each pipeline on Train only.
- Models: most-frequent dummy; Multinomial Naive Bayes, Logistic Regression, and Linear SVM on each feature representation. Seed: 42.
- Environment for this run: Python 3.14.3, scikit-learn 1.9.0, NumPy 2.5.3.

## Results

| Validation candidate | Macro-F1 |
|---|---:|
| Combined word + character TF-IDF, Logistic Regression | **0.7175** |
| Word TF-IDF, Linear SVM | 0.6868 |
| Combined TF-IDF, Linear SVM | 0.6864 |
| Character TF-IDF, Linear SVM | 0.6838 |
| Word TF-IDF, Logistic Regression | 0.6602 |
| Character TF-IDF, Logistic Regression | 0.6133 |
| Word TF-IDF, Multinomial Naive Bayes | 0.6093 |
| Combined TF-IDF, Multinomial Naive Bayes | 0.6034 |
| Character TF-IDF, Multinomial Naive Bayes | 0.6032 |
| Most-frequent dummy | 0.1667 |

The leading candidate has validation accuracy **0.7143** (45 of 63 correct). Its per-class F1 is Negative **0.681**, Neutral **0.872**, and Positive **0.600**. Positive recall is **12 of 21**, the weakest class recall. The confusion matrix below has true labels as rows and predictions as columns.

| True \ predicted | Negative | Neutral | Positive |
|---|---:|---:|---:|
| Negative | 16 | 0 | 5 |
| Neutral | 2 | 17 | 2 |
| Positive | 8 | 1 | 12 |

## Interpretation and limits

The combined Logistic Regression pipeline is the current **Egyptian validation leader**, not the final project model. Eighteen validation messages are misclassified; eight Positive messages are called Negative. Those cases deserve manual error analysis before choosing a new feature or model change. The validation set has only 63 messages, so small score differences are uncertain.

The dataset is synthetic, its draft labels all matched the single owner's reviewed labels, and related patterns may remain across splits despite the duplicate checks. A model can learn generation style or scenario cues. The English and MSA datasets have not been accepted into the unified build. No claim about real customer feedback or all three languages follows from this run.

## Reproduce

From the repository root, use an environment with the recorded dependencies and run `python -m src.train_egyptian_baselines`. The script checks the frozen input checksum before fitting and writes the detailed JSON report to `outputs/egyptian-baselines-v1/validation_results.json`. That generated output directory is ignored by Git; this document preserves the main run evidence in the repository.

Next experiment: inspect the 18 validation errors by text, label, prediction, and scenario. Keep the Test split untouched. An independently authored Egyptian challenge set would provide stronger external evidence later.
