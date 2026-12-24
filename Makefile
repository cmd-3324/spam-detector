PYTHON = python
.PHONY: help now train run test clean act setup install look-git flowit listme fme smoke backup sflow

help:
	@echo "Commands available are:"
	@echo "  now     -> Run a quick check to ensure Makefile is working"
	@echo "  setup   -> Install all packages from requirements.txt"
	@echo "  act     -> Activate Venv "
	@echo "  install -> Install a package (make install pkg=name) and freeze"
	@echo "  train   -> Train the spam detector model"
	@echo "  run     -> Run predictions"
	@echo "  smoke   -> Train then run two sample predictions"
	@echo "  test    -> Run pytest if tests exist"
	@echo "  clean   -> Clean up all __pycache__ and pytest caches"
	@echo "  listme  -> shows content of flowchart.txt in structure folder"
	@echo "  flowit  -> to update to flowchart.txt"
	@echo "  sflow   -> Prints flowchart.txt"
	@echo "  backup  -> To backupt to google drive( script is in automation folder)."
	@echo "  look-git -> Runs git log , showing author, timestamp and hash of commits."
	@echo "  fme     -> cd to source code."

now:
	@echo "Test passed. Make File works."

fme:
	@cd src/spam_detector && powershell -NoExit -Command "Write-Host 'Entered src/spam_detector (type exit to return)' -ForegroundColor Cyan"

setup:
	pip install -r requirements.txt

install:
	@pip install $(pkg) && pip freeze > requirements.txt

sflow:
	@powershell -NoProfile -Command "[Console]::OutputEncoding=[Text.Encoding]::UTF8; Get-Content -Raw -Encoding UTF8 structure/flowchart.txt"
	
train:
	$(PYTHON) src/spam_detector/train.py

run:
	$(PYTHON) src/spam_detector/predict.py

act:
	@powershell && .venv\Scripts\activate

smoke:
	$(PYTHON) src/spam_detector/train.py
	$(PYTHON) src/spam_detector/predict.py "WINNER!! Free prize claim now call this number"
	$(PYTHON) src/spam_detector/predict.py "Hey, are we still meeting for lunch tomorrow?"

look-git:
	@git log --pretty=format:"%h %ai %an"

backup:
	@python automation/backup.py
	
test:
	pytest -q

clean:
	@powershell -NoProfile -ExecutionPolicy Bypass -File scripts/clean.ps1

flowit:
	python automation/flowIt.py

listme:
	@powershell -NoProfile -Command "[Console]::OutputEncoding=[Text.Encoding]::UTF8; Get-Content -Raw -Encoding UTF8 structure/flowchart.txt"
