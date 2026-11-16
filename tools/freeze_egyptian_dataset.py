"""Validate the owner-reviewed Egyptian CSV and write an immutable v1 release."""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from difflib import SequenceMatcher
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/egyptian-arabic-gold/egyptian_sentiment_draft.csv"
RELEASE = ROOT / "data/egyptian-arabic-gold/egyptian_v1.csv"
MANIFEST = ROOT / "data/egyptian-arabic-gold/egyptian_v1_manifest.json"
LABELS = {"Negative", "Neutral", "Positive"}
SPLITS = {"Train": 315, "Validation": 63, "Test": 72}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def normalise(text: str) -> str:
    return " ".join(text.replace("،", " ").replace("؟", " ").replace(".", " ").split())


def main() -> None:
    with SOURCE.open("r", encoding="utf-8-sig", newline="") as handle:
        records = list(csv.DictReader(handle))
    if len(records) != 450:
        raise ValueError(f"Expected 450 rows; found {len(records)}")
    ids = [r["item_id"] for r in records]
    texts = [r["text"].strip() for r in records]
    if len(set(ids)) != 450 or len(set(texts)) != 450 or any(not t for t in texts):
        raise ValueError("IDs and nonempty texts must be unique")
    if any(r["review_status"] != "Approved" for r in records):
        raise ValueError("Every record must be approved")
    if any(r["review_label"] not in LABELS for r in records):
        raise ValueError("Every record needs a valid reviewed label")
    if any(r["source_type"] != "AI_draft" for r in records):
        raise ValueError("Unexpected or missing source provenance")
    label_counts = Counter(r["review_label"] for r in records)
    split_counts = Counter(r["split"] for r in records)
    if label_counts != Counter({label: 150 for label in LABELS}) or split_counts != Counter(SPLITS):
        raise ValueError(f"Unexpected balance: {label_counts}, {split_counts}")

    normalised = [normalise(t) for t in texts]
    if len(set(normalised)) != 450:
        raise ValueError("Duplicate text after punctuation/space normalisation")
    near_pairs = []
    for left in range(len(records)):
        for right in range(left + 1, len(records)):
            if records[left]["split"] == records[right]["split"]:
                continue
            if records[left]["scenario"] != records[right]["scenario"]:
                continue
            similarity = SequenceMatcher(None, normalised[left], normalised[right]).ratio()
            if similarity >= 0.88:
                near_pairs.append({"left": ids[left], "right": ids[right], "similarity": round(similarity, 3)})
    fields = ["item_id", "text", "label", "language", "source_type", "scenario", "split"]
    with RELEASE.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for record in records:
            writer.writerow({
                "item_id": record["item_id"],
                "text": record["text"].strip(),
                "label": record["review_label"],
                "language": "Egyptian Arabic",
                "source_type": record["source_type"],
                "scenario": record["scenario"],
                "split": record["split"],
            })

    manifest = {
        "version": "egyptian_v1",
        "frozen_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_file": SOURCE.relative_to(ROOT).as_posix(),
        "source_sha256": sha256(SOURCE),
        "release_file": RELEASE.relative_to(ROOT).as_posix(),
        "release_sha256": sha256(RELEASE),
        "review": "450 rows marked Approved with reviewed labels in the owner-maintained source CSV; no independent review is claimed",
        "provenance": "AI-drafted synthetic customer-feedback messages",
        "record_count": len(records),
        "label_counts": dict(sorted(label_counts.items())),
        "split_counts": dict(sorted(split_counts.items())),
        "near_duplicate_cross_split_pairs_at_0_88": near_pairs,
        "split_policy": "Preserved owner-reviewed split assignments; exact duplicates excluded and close cross-split pairs inspected algorithmically",
        "limitations": ["Synthetic language and repeated phrasings", "No real customer traffic in this release", "Original situation groups cannot be recovered reliably after owner rewrites"],
    }
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
