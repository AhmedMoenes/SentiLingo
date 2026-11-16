"""Frozen Egyptian data and the model used by the current demo."""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.svm import LinearSVC


ROOT = Path(__file__).resolve().parents[1]
DATASET_PATH = ROOT / "data/egyptian-arabic-gold/egyptian_v1.csv"
MANIFEST_PATH = ROOT / "data/egyptian-arabic-gold/egyptian_v1_manifest.json"
LABELS = ("Negative", "Neutral", "Positive")
SELECTED_CANDIDATE = "combined_LogisticRegression"
MAX_TEXT_LENGTH = 2_000


@dataclass(frozen=True)
class FrozenDataset:
    version: str
    sha256: str
    rows: list[dict[str, str]]
    split_counts: dict[str, int]

    def rows_for(self, split: str) -> list[dict[str, str]]:
        return [row for row in self.rows if row["split"] == split]


@dataclass(frozen=True)
class Prediction:
    label: str
    probability: float


@dataclass(frozen=True)
class ModelBundle:
    pipeline: Pipeline
    dataset_version: str
    dataset_sha256: str
    train_count: int

    def predict(self, texts: list[str]) -> list[Prediction]:
        for text in texts:
            validate_text(text)
        if not texts:
            return []

        labels = self.pipeline.predict(texts)
        scores = self.pipeline.predict_proba(texts)
        classes = list(self.pipeline.classes_)
        return [
            Prediction(str(label), float(row[classes.index(label)]))
            for label, row in zip(labels, scores, strict=True)
        ]


def validate_text(text: str) -> None:
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Enter a message with at least one non-space character.")
    if len(text) > MAX_TEXT_LENGTH:
        raise ValueError(f"Message is longer than {MAX_TEXT_LENGTH:,} characters.")


def load_frozen_dataset() -> FrozenDataset:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    actual_hash = hashlib.sha256(DATASET_PATH.read_bytes()).hexdigest()
    if actual_hash != manifest["release_sha256"]:
        raise ValueError("Dataset checksum differs from the frozen v1 manifest.")

    with DATASET_PATH.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    split_counts = dict(Counter(row["split"] for row in rows))
    if len(rows) != manifest["record_count"] or split_counts != manifest["split_counts"]:
        raise ValueError("Dataset rows or split counts differ from the frozen manifest.")
    if len({row["item_id"] for row in rows}) != len(rows):
        raise ValueError("Dataset contains duplicate item IDs.")
    if any(not row["text"].strip() or row["label"] not in LABELS for row in rows):
        raise ValueError("Dataset contains an empty message or unsupported label.")

    return FrozenDataset(manifest["version"], actual_hash, rows, split_counts)


def make_features(kind: str):
    if kind == "word":
        return TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True)
    if kind == "char":
        return TfidfVectorizer(analyzer="char", ngram_range=(2, 5), min_df=2, sublinear_tf=True)
    if kind == "combined":
        return FeatureUnion([("word", make_features("word")), ("char", make_features("char"))])
    raise ValueError(f"Unknown feature representation: {kind}")


def make_pipeline(features: str, classifier: str) -> Pipeline:
    if classifier == "MultinomialNB":
        estimator = MultinomialNB()
    elif classifier == "LogisticRegression":
        estimator = LogisticRegression(max_iter=1_000, random_state=42)
    elif classifier == "LinearSVC":
        estimator = LinearSVC(random_state=42)
    else:
        raise ValueError(f"Unknown classifier: {classifier}")
    return Pipeline([("tfidf", make_features(features)), ("classifier", estimator)])


def load_model() -> ModelBundle:
    """Fit the selected candidate on Train only; Validation and Test stay untouched."""
    dataset = load_frozen_dataset()
    train = dataset.rows_for("Train")
    if {row["label"] for row in train} != set(LABELS):
        raise ValueError("Train must contain all three sentiment labels.")

    pipeline = make_pipeline("combined", "LogisticRegression")
    pipeline.fit([row["text"] for row in train], [row["label"] for row in train])
    return ModelBundle(pipeline, dataset.version, dataset.sha256, len(train))
