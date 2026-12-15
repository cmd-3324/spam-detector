# spam-detector

SMS spam / ham classifier built with scikit-learn. Train a bag-of-words + Multinomial Naive Bayes pipeline, save it under `models/`, then classify messages from the CLI.

## Layout

```
spam-detector/
├── src/spam_detector/
│   ├── train.py      # load SMS data → fit Pipeline → save joblib
│   └── predict.py    # load joblib → interactive / one-shot predict
├── data/raw/sms+spam+collection/
│   └── SMSSpamCollection
├── models/           # spam_detector.joblib (gitignored)
├── automation/       # project tree helper (flowIt)
├── scripts/          # preferred PowerShell wrappers (bootstrap / train / predict / clean / smoke)
├── infra/            # Pulumi scaffold (not wired yet)
├── Makefile
└── requirements.txt
```

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Or:

```powershell
.\scripts\bootstrap.ps1
```

## Train

Uses UCI-style [SMS Spam Collection](data/raw/sms+spam+collection/) (`label\ttext`).

```powershell
python src/spam_detector/train.py
# or
make train
# or
.\scripts\train.ps1
```

Writes `models/spam_detector.joblib` and prints hold-out accuracy / precision / recall / F1.

## Predict

```powershell
# interactive
python src/spam_detector/predict.py
make run
.\scripts\predict.ps1

# one-shot
python src/spam_detector/predict.py "Free entry to win a prize now"
.\scripts\predict.ps1 "See you at the office tomorrow"
```

## Scripts (preferred automation)

| Script | Purpose |
|--------|---------|
| `scripts/bootstrap.ps1` | Create `.venv` + install requirements |
| `scripts/train.ps1` | Train from repo root |
| `scripts/predict.ps1` | Predict (interactive or args) |
| `scripts/clean.ps1` | Remove `__pycache__` / pytest caches |
| `scripts/smoke.ps1` | Train + two sample predictions |

Existing `automation/flowIt.py` is unchanged (flowchart refresh via `make flowit`).

## Makefile

| Target | Action |
|--------|--------|
| `make setup` | `pip install -r requirements.txt` |
| `make train` | Train model |
| `make run` | Interactive predict |
| `make clean` | Clear Python caches |
| `make flowit` | Update `structure/flowchart.txt` |
| `make smoke` | Train + sample predictions |

## Data note

Training uses only `data/raw/sms+spam+collection/`. Other folders under `data/raw/` (e.g. iris, student performance) are unrelated leftovers and are ignored by the trainer.
