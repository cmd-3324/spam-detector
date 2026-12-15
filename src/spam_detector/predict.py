"""
Interactive CLI for the trained SMS spam detector.

Expects a fitted ``sklearn.pipeline.Pipeline`` at ``models/spam_detector.joblib``
(produced by ``train.py``). Raw text goes in; ham / spam + spam probability
come out.

Usage
-----
From the repository root::

    python src/spam_detector/predict.py
    make run
    .\\scripts\\predict.ps1

Optional one-shot::

    python src/spam_detector/predict.py "WIN a FREE prize now!!!"
"""

from __future__ import annotations

import sys
from pathlib import Path

import joblib
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parents[2]
MODEL_PATH = ROOT / "models" / "spam_detector.joblib"


def load_model(path: Path = MODEL_PATH) -> Pipeline:
    """Load the joblib pipeline; fail with a clear message if missing."""
    if not path.is_file():
        raise FileNotFoundError(
            f"Model not found at {path}. Train first:\n"
            "  python src/spam_detector/train.py\n"
            "  make train\n"
            "  .\\scripts\\train.ps1"
        )
    model = joblib.load(path)
    if not hasattr(model, "predict"):
        raise TypeError(f"Artifact at {path} has no predict(); retrain with train.py")
    return model


def predict_message(model: Pipeline, message: str) -> tuple[str, float]:
    """
    Return ``(label, spam_probability)`` for one message.

    ``label`` is ``"SPAM"`` or ``"HAM"``. Probability is P(spam).
    """
    text = message.strip()
    if not text:
        raise ValueError("Message is empty")

    prediction = int(model.predict([text])[0])
    probabilities = model.predict_proba([text])[0]
    spam_probability = float(probabilities[1])
    label = "SPAM" if prediction == 1 else "HAM"
    return label, spam_probability


def print_prediction(label: str, spam_probability: float) -> None:
    print(f"Prediction: {label}")
    print(f"Spam probability: {spam_probability:.2%}")


def interactive_loop(model: Pipeline) -> None:
    """Read messages from stdin until the user types ``exit``."""
    print("Spam detector ready. Type a message, or 'exit' to quit.")
    while True:
        try:
            message = input("\nEnter a message (or 'exit'): ")
        except (EOFError, KeyboardInterrupt):
            print("\nBye.")
            break

        if message.strip().lower() == "exit":
            print("Bye.")
            break

        try:
            label, spam_probability = predict_message(model, message)
        except ValueError as exc:
            print(f"Skipped: {exc}")
            continue

        print_prediction(label, spam_probability)


def main(argv: list[str] | None = None) -> None:
    args = list(sys.argv[1:] if argv is None else argv)
    model = load_model()

    if args:
        message = " ".join(args)
        label, spam_probability = predict_message(model, message)
        print_prediction(label, spam_probability)
        return

    interactive_loop(model)


if __name__ == "__main__":
    main()
