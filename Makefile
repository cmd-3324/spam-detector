PYTHON = python
.PHONY: help now train run test clean setup install look-git flowit listme fme

help:
	@echo "Commands available are:"
	@echo "  now     -> Run a quick check to ensure Makefile is working"
	@echo "  setup   -> Install all packages from requirements.txt"
	@echo "  install -> Install a package (make install pkg=name) and freeze"
	@echo "  train   -> Train the spam detector model"
	@echo "  run     -> Run predictions"
	@echo "  test    -> Run pytest on predict.py and train.py"
	@echo "  clean   -> Clean up all __pycache__ and pytest caches"
	@echo " listme   -> shows content of flowchart.txt in structure folder"
	@echo " flowit   -> to update to flowchart.txt "
	@echo " look-git -> Runs git log , showing author, timestamp and hash of commits."
	@echo " fme      -> cd to source code."
now:
	@echo "Test passed. Make File works."

fme:
	cd src/spam_detector/

setup:
	pip install -r requirements.txt

install:
	@pip install $(pkg) && pip freeze > requirements.txt

train:
	$(PYTHON) train.py

run:
	$(PYTHON) predict.py

look-git:
	@git log --pretty=format:"%h %ai %an"

test:
	pytest predict.py train.py

clean:
	@for /d /r . %%d in (__pycache__ .pytest_cache) do @if exist "%%d" rd /s /q "%%d"

flowit:
	python automation/flowIt.py

listme:
	@cat structure/flowchart.txt
