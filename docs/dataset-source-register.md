# SentiLingo Dataset Source Register

## Approved Strategy

On 14 November 2026, the team confirmed Twitter US Airline Sentiment as the primary English customer-support source. ArSarcasm-v2 records tagged as Modern Standard Arabic (MSA) or Egyptian remain the primary Arabic sources. A separate human-reviewed customer-feedback set will test support and review messages in all three language varieties. Benchmark and customer-feedback results will be reported separately.

No raw third-party dataset will be committed to Git. A source is accepted into Dataset v1 only after the team verifies its licence, access method, schema, label distribution, duplicates, and sample quality.

## Source Register

| ID | Source | Language and domain | Intended role | Licence or terms | Status and required action |
|---|---|---|---|---|---|
| DS-01 | [Twitter US Airline Sentiment](https://www.kaggle.com/datasets/crowdflower/twitter-airline-sentiment) | English airline complaints, questions, and praise | Primary English training and benchmark data | CC BY-NC-SA 4.0 is declared by a converted dataset card; retain a dated copy of the original Kaggle terms before final acceptance | Approved as the source choice; manual audit and terms evidence are still required. Keep raw records outside Git. |
| DS-02 | [ArSarcasm-v2](https://github.com/iabufarha/ArSarcasm-v2) | MSA and Egyptian social-media text | Primary Arabic training and benchmark data | MIT licence declared in the repository | Approved as the source choice; manual sample audit is still required. |
| DS-03 | Team customer-feedback evaluation set | English, MSA, and Egyptian support and review scenarios | Separate cross-domain evaluation | Original team-authored text or voluntarily supplied text with documented consent | Planned. Minimum 90 examples; preferred target 180. A second team member reviews every label. |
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
| ArSarcasm-v2 | 12,548 UTF-8 rows; selected MSA slice has 8,562 records and selected Egyptian slice has 2,675 records; no blank text | Keep only the `msa` and `egypt` dialect slices; preserve the supplied three-class labels; inspect duplicates, sarcasm, and ambiguous examples before splitting. |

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

## Work Division for Three Core Developers

| Owner | Immediate responsibility | Evidence to return |
|---|---|---|
| Developer 1 | Audit Twitter US Airline Sentiment and preserve the source-terms evidence | Terms copy, file inventory, label counts, data-quality findings, and 30-example audit: 10 per sentiment |
| Developer 2 | Audit the MSA slice of ArSarcasm-v2 | Licence copy, MSA label counts, duplicate findings, and 30-example audit: 10 per sentiment |
| Developer 3 | Audit the Egyptian slice of ArSarcasm-v2 and maintain this register | Egyptian label counts, duplicate findings, 30-example audit: 10 per sentiment, and consolidated decision |

Each owner reviews at least 20 percent of another developer's sample before the team approves Dataset v1.

## Evaluation Boundary

The report will present two kinds of results:

1. Benchmark results on held-out records from the original sources.
2. Customer-feedback results on the separate support and review evaluation set.

The team will not claim that benchmark performance represents customer-feedback performance unless the separate evaluation supports that conclusion.
