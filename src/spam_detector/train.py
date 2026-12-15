"""
Train a spam / ham SMS classifier and persist it as a single joblib artifact.

Pipeline
--------
1. Load tab-separated SMSSpamCollection (label \\t text).
2. Encode labels: ham -> 0, spam -> 1.
3. Stratified train / test split.
4. Fit ``CountVectorizer`` + ``MultinomialNB`` inside one ``Pipeline``.
5. Report accuracy, precision, recall, F1 on the hold-out set.
6. Save the fitted pipeline to ``models/spam_detector.joblib``.

Usage
-----
From the repository root::

    python src/spam_detector/train.py
    make train
    .\\scripts\\train.ps1
"""

from __future__ import annotations

from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

# ---------------------------------------------------------------------------
# Paths (resolved from this file so CWD does not matter)
# ---------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "data" / "raw" / "sms+spam+collection" / "SMSSpamCollection"
MODEL_DIR = ROOT / "models"
MODEL_PATH = MODEL_DIR / "spam_detector.joblib"

LABEL_MAP = {"ham": 0, "spam": 1}
RANDOM_STATE = 42
TEST_SIZE = 0.2


def load_sms_dataset(path: Path = DATA_PATH) -> tuple[pd.Series, pd.Series]:
    """Load SMSSpamCollection into text series ``X`` and binary label series ``y``."""
    if not path.is_file():
        raise FileNotFoundError(
            f"SMS dataset not found at {path}. "
            "Place SMSSpamCollection under data/raw/sms+spam+collection/."
        )

    frame = pd.read_csv(
        path,
        sep="\t",
        header=None,
        names=["label", "text"],
        dtype=str,
        encoding="utf-8",
    )
    frame = frame.dropna(subset=["label", "text"])
    frame["label"] = frame["label"].str.strip().str.lower()
    frame["text"] = frame["text"].str.strip()
    frame = frame[frame["label"].isin(LABEL_MAP)]

    if frame.empty:
        raise ValueError(f"No usable ham/spam rows in {path}")

    X = frame["text"]
    y = frame["label"].map(LABEL_MAP).astype(int)
    return X, y


def build_pipeline() -> Pipeline:
    """Bag-of-words features + Multinomial Naive Bayes classifier."""
    return Pipeline(
        steps=[
            (
                "vectorizer",
                CountVectorizer(
                    lowercase=True,
                    stop_words="english",
                    min_df=2,
                ),
            ),
            ("clf", MultinomialNB()),
        ]
    )


def train_and_evaluate(
    X: pd.Series,
    y: pd.Series,
    *,
    test_size: float = TEST_SIZE,
    random_state: int = RANDOM_STATE,
) -> tuple[Pipeline, dict[str, float]]:
    """Fit the pipeline and return it with hold-out metrics."""
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )

    model = build_pipeline()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    metrics = {
        "accuracy": float(accuracy_score(y_test, y_pred)),
        "precision": float(precision_score(y_test, y_pred, pos_label=1)),
        "recall": float(recall_score(y_test, y_pred, pos_label=1)),
        "f1": float(f1_score(y_test, y_pred, pos_label=1)),
        "n_train": int(len(X_train)),
        "n_test": int(len(X_test)),
    }

    print(classification_report(y_test, y_pred, target_names=["ham", "spam"]))
    return model, metrics


def save_model(model: Pipeline, path: Path = MODEL_PATH) -> Path:
    """Persist the fitted pipeline; create parent directories if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, path)
    return path


def main() -> None:
    X, y = load_sms_dataset()

    print(f"Loaded {len(X)} messages from {DATA_PATH.name}")
    print(f"Class balance - ham: {(y == 0).sum()}, spam: {(y == 1).sum()}")

    model, metrics = train_and_evaluate(X, y)

    print(
        "Hold-out metrics - "
        f"accuracy={metrics['accuracy']:.4f}  "
        f"precision={metrics['precision']:.4f}  "
        f"recall={metrics['recall']:.4f}  "
        f"f1={metrics['f1']:.4f}"
    )

    saved = save_model(model)
    print(f"Saved pipeline -> {saved}")


if __name__ == "__main__":
    main()
