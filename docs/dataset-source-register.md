# SentiLingo Dataset Source Register

## Approved Strategy

On 16 November 2026, the Egyptian slice of ArSarcasm-v2 was replaced by a 450-record Egyptian Arabic synthetic dataset. The project owner marked all records Approved and revised text in the source CSV. The reviewed release is `data/egyptian-arabic-gold/egyptian_v1.csv`; its checksum and validation findings are in `egyptian_v1_manifest.json`. Twitter US Airline Sentiment remains the selected English source and the MSA slice of ArSarcasm-v2 remains the selected MSA source.

The Egyptian release has 150 records per sentiment across ten customer-feedback scenarios and frozen splits of 315 Train, 63 Validation, and 72 Test. There are no exact duplicate texts or cross-split near duplicates at the documented character-similarity threshold. Text revision means the original situation groups cannot be reliably reconstructed, so semantic overlap is still possible. The rejected ArSarcasm-v2 Egyptian slice remains documented as audit evidence.

No raw third-party dataset will be committed to Git. English and MSA acceptance still require licence, access, schema, label, duplicate, and sample-quality checks. The Egyptian synthetic release is suitable for capstone experiments, with the limitations in its dataset card.

## Source Register

| ID | Source | Language and domain | Intended role | Licence or terms | Status and required action |
|---|---|---|---|---|---|
| DS-01 | [Twitter US Airline Sentiment](https://www.kaggle.com/datasets/crowdflower/twitter-airline-sentiment) | English airline complaints, questions, and praise | Primary English training and benchmark data | CC BY-NC-SA 4.0 is declared by a converted dataset card; retain a dated copy of the original Kaggle terms before final acceptance | Approved as the source choice; manual audit and terms evidence are still required. Keep raw records outside Git. |
| DS-02 | [ArSarcasm-v2](https://github.com/iabufarha/ArSarcasm-v2) | Modern Standard Arabic social-media text | Primary MSA training and benchmark data | MIT licence declared in the repository | Limited to the `msa` slice. The Egyptian slice is rejected from Dataset v1 because its manual audit found substantial dialect and label noise. |
| DS-03 | [SentiLingo Egyptian Arabic synthetic v1](../data/egyptian-arabic-gold/README.md) | Egyptian Arabic support, service, and review scenarios | Egyptian capstone adaptation and validation; Test reserved | AI-drafted synthetic text reviewed by one owner; choose public reuse terms before distribution. | Frozen 450-record v1, 150 per sentiment; all rows Approved. Synthetic and single-reviewer limitations apply. |
| DS-04 | [SemEval-2017 Task 4A](https://alt.qcri.org/semeval2017/task4/index.php?id=data-and-tools) | English and Arabic general tweets | Backup academic benchmark | Official task data; verify access and tweet-content conditions | Backup only. Do not displace the customer-feedback evaluation set. |
| DS-05 | [ASTD](https://github.com/mahmoudnabil/ASTD) | Egyptian and Arabic tweets | Backup Egyptian source | GPL-2.0 declared in the repository | Not selected initially because its objective and mixed labels require a more uncertain mapping. |
| DS-06 | [HARD](https://github.com/elnagara/HARD-Arabic-Dataset) | MSA and dialectal hotel reviews | Potential Arabic review source | No explicit repository licence found during review | Rejected as a primary source unless the author confirms permission. |
| DS-07 | JERD Jumia Egypt Reviews | Egyptian, MSA, English, and Franco-Arabic e-commerce reviews | Potential external business-domain data | CC BY-NC-ND 4.0 reported by the provider | Not selected because the no-derivatives restriction requires further review. |
| DS-08 | Multilingual Amazon Reviews Corpus | English product reviews | Previous primary English candidate | The former AWS Open Data Registry entry is deprecated and no longer hosts the dataset | Not selected. This narrows English review-domain coverage but removes an unavailable dependency. |

## Initial Source Audit Findings

The local files have been inspected before preparation. These findings describe the raw sources and do not yet make them Dataset v1.

| Source | Raw-file findings | Required preparation |
|---|---|---|
| Twitter US Airline Sentiment | 14,640 rows; 9,178 Negative, 3,099 Neutral, and 2,363 Positive; no blank text; 185 duplicate-text groups; 26 duplicate-text groups with conflicting labels; 238 records below 0.60 label confidence | Remove duplicate and conflicting-text groups before splitting; manually review low-confidence records; mask mentions and URLs; exclude names, locations, coordinates, time zones, and other unused personal metadata. |
| ArSarcasm-v2 | 12,548 UTF-8 rows; the MSA slice has 8,562 records and the Egyptian slice has 2,675 records; no blank text. In the 90-record Egyptian manual audit, 46 records were kept, 6 required discussion, and 38 were removed. | Keep only the `msa` slice for Dataset v1. Retain the Egyptian audit results as decision evidence, but do not train or evaluate Dataset v1 on the rejected Egyptian slice. |
| SentiLingo Egyptian Arabic synthetic v1 | 450 filled, unique text strings; 150 per sentiment; ten customer-feedback scenarios with 45 records each. All rows marked Approved; draft and review labels match, with no review notes. | Frozen v1 passed count, balance, uniqueness, and near-duplicate checks. Use the manifest and dataset card; seek an independently authored external challenge set before real-world claims. |

## Label Policy

| Source label | SentiLingo label | Rule |
|---|---|---|
| Negative | Negative | Preserve the supplied label. |
| Neutral | Neutral | Preserve the supplied label. |
| Positive | Positive | Preserve the supplied label. |

Mixed, conflicting, empty, duplicated, or uncertain examples are flagged for review rather than silently assigned to Neutral.

## Acceptance Checklist

A developer must complete the following checks before a dataset becomes approved data:

1. Save the official source link and citation.
2. Save the full licence or usage terms and the date checked.
3. Confirm that the dataset can be used for this academic project.
4. Record the file names, formats, encodings, columns, and approximate size.
5. Count records by language or dialect and sentiment label.
6. Manually inspect at least 15 examples for each available label.
7. Record missing text, conflicting labels, malformed rows, and obvious duplicates.
8. Decide whether the source is accepted, limited to evaluation, retained as backup, or rejected.
9. Store raw data outside Git and record a checksum for reproducibility.

## Owner Review

One project owner marked all 450 records Approved and revised source text before the release was frozen. The source records contain no review notes, and every reviewed label matches the draft label. This is a single-owner review; no independent annotation agreement is claimed.

## Evaluation Boundary

The first report presents Egyptian-only validation results from Train and Validation. The Egyptian Test split remains untouched until the full configuration is locked. The final report must present English, MSA, and Egyptian results separately on frozen held-out data.

Because the Egyptian texts are AI drafted and use repeated patterns, a model may learn generation style instead of customer sentiment. Report this provenance and limitation explicitly. Do not call v1 representative real-world data. Test on authorised real customer feedback before making production claims.
