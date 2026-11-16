"""Run first Egyptian-only classical sentiment baselines on frozen Train/Validation."""

from __future__ import annotations

import json
import platform
import time
from collections import Counter
from datetime import datetime, timezone

import numpy as np
import sklearn
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score

from src.product_model import LABELS, ROOT, load_frozen_dataset, make_pipeline

OUTPUT = ROOT / "outputs/egyptian-baselines-v1/validation_results.json"


def main() -> None:
    dataset = load_frozen_dataset()
    train = dataset.rows_for("Train")
    validation = dataset.rows_for("Validation")
    if set(r["item_id"] for r in train) & set(r["item_id"] for r in validation):
        raise ValueError("Train/Validation ID overlap")
    x_train = [r["text"] for r in train]
    y_train = [r["label"] for r in train]
    x_validation = [r["text"] for r in validation]
    y_validation = [r["label"] for r in validation]
    if set(y_train) != set(LABELS) or set(y_validation) != set(LABELS):
        raise ValueError("Every class must be present in both working splits")

    experiments = [("dummy_most_frequent", DummyClassifier(strategy="most_frequent"))]
    for features in ("word", "char", "combined"):
        for estimator in ("MultinomialNB", "LogisticRegression", "LinearSVC"):
            experiments.append((f"{features}_{estimator}", make_pipeline(features, estimator)))

    results = []
    for name, pipeline in experiments:
        started = time.perf_counter()
        pipeline.fit(x_train, y_train)
        fit_seconds = time.perf_counter() - started
        started = time.perf_counter()
        predictions = pipeline.predict(x_validation)
        predict_seconds = time.perf_counter() - started
        results.append({
            "name": name,
            "validation_macro_f1": round(float(f1_score(
                y_validation, predictions, labels=LABELS, average="macro"
            )), 4),
            "validation_accuracy": round(float(accuracy_score(y_validation, predictions)), 4),
            "per_class": classification_report(
                y_validation, predictions, labels=LABELS, output_dict=True, zero_division=0
            ),
            "confusion_matrix_labels": LABELS,
            "confusion_matrix": confusion_matrix(y_validation, predictions, labels=LABELS).tolist(),
            "fit_seconds": round(fit_seconds, 3),
            "predict_seconds": round(predict_seconds, 3),
        })
        print(f"{name:32} macro-F1={results[-1]['validation_macro_f1']:.4f}")

    ranked = sorted(results, key=lambda r: (-r["validation_macro_f1"], r["fit_seconds"], r["name"]))
    report = {
        "scope": "Egyptian Arabic synthetic dataset only; validation results, not final test performance",
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "dataset_version": dataset.version,
        "dataset_sha256": dataset.sha256,
        "train_count": len(train),
        "validation_count": len(validation),
        "test_count_reserved": dataset.split_counts["Test"],
        "train_label_counts": dict(Counter(y_train)),
        "validation_label_counts": dict(Counter(y_validation)),
        "selection_metric": "Validation macro-F1 within Egyptian Arabic",
        "selected_validation_candidate": ranked[0]["name"],
        "python_version": platform.python_version(),
        "sklearn_version": sklearn.__version__,
        "numpy_version": np.__version__,
        "random_state": 42,
        "results": ranked,
        "limitations": [
            "Synthetic examples with repeated patterns can inflate validation performance",
            "No English or MSA comparison in this run",
            "Test split was reserved and not evaluated",
        ],
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Report: {OUTPUT}")


if __name__ == "__main__":
    main()
