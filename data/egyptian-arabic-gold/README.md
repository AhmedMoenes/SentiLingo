# Egyptian Arabic sentiment dataset v1

This dataset contains 450 AI-drafted Egyptian Arabic customer-feedback messages. The project owner reviewed the source CSV and marked all rows Approved. `egyptian_v1.csv` is the frozen, owner-reviewed release for the first Egyptian-only experiments. Its synthetic origin remains part of the dataset identity.

## Files

- `egyptian_sentiment_draft.csv`: UTF-8 with BOM for Excel compatibility; 450 records.
- `egyptian_v1.csv`: frozen experiment input using reviewed labels.
- `egyptian_v1_manifest.json`: source and release checksums, counts, and validation findings.
- The review workbook is in `outputs/egyptian-gold-dataset-20261116/SentiLingo_Egyptian_Dataset_Review.xlsx` and contains the same records with editable review fields.

## Composition

| Item | Draft count |
|---|---:|
| Negative | 150 |
| Neutral | 150 |
| Positive | 150 |
| Train | 315 |
| Validation | 63 |
| Test | 72 |
| Customer-feedback scenarios | 10 |

The messages cover telecom, banking and payments, product reviews, food delivery, transport, apps, healthcare appointments, training, utilities, and local services. The original draft used related phrasings of customer situations. The owner revised the text; original situation groups can no longer be inferred reliably. The release check found no exact duplicates or cross-split near duplicates at a character similarity threshold of 0.88 within scenarios. This does not prove the absence of semantic overlap.

## Columns

`item_id`, `text`, `draft_label`, `scenario`, `split`, `source_type`, `review_status`, `review_label`, `review_notes`.

`source_type` is `AI_draft` for every record. The frozen release uses `review_label` as `label`. All 450 rows are marked Approved. Reviewed and draft labels match for all rows; the source CSV has no review notes. The owner's review is self-reported in the file, and no second reviewer is claimed.

## Release and intended use

The release has 450 distinct IDs and texts, no blank text or labels, 150 records per class, and 315/63/72 records in Train/Validation/Test. The SHA-256 checksum is recorded in the manifest. Use Train to fit models, Validation to compare choices, and Test only after the full model configuration is locked. An edit to the release requires a new version and checksum.

The intended use is capstone experimentation and error analysis for Egyptian Arabic customer sentiment. This dataset is not a measure of real customer traffic. It should not be used for deployment claims or as a demographic sample of Egyptian speakers.

## Provenance and limitations

The messages were drafted by AI and then reviewed by one project owner. They are synthetic support and review scenarios, with limited linguistic and domain variety. Similar structures and topic words may make validation easier than a real support inbox. There is no independent agreement measure, and all labels match their draft labels. An external set of authorised real feedback would be needed to estimate real-world performance.

No personal customer messages were used. Do not mix future real customer records into this file without a separate permission and privacy review. Decide public reuse terms before publishing the dataset outside the project repository.

## Maintenance

The source CSV is retained for review evidence. The frozen file is the experiment input. Do not silently edit the frozen file; regenerate it from a reviewed source and save a new version if corrections are needed.
