PYTHON = python
.PHONY: help now train run test clean setup install look-git

help:
	@echo "Commands available are:"
	@echo "  now     -> Run a quick check to ensure Makefile is working"
	@echo "  setup   -> Install all packages from requirements.txt"
	@echo "  install -> Install a package (make install pkg=name) and freeze"
	@echo "  train   -> Train the spam detector model"
	@echo "  run     -> Run predictions"
	@echo "  test    -> Run pytest on predict.py and train.py"
	@echo "  clean   -> Clean up all __pycache__ and pytest caches"

now:
	@echo "Test passed. Make File works."

setup:
	pip install -r requirements.txt

install:
	@if "$(pkg)"=="" (echo Usage: make install pkg=name && exit /b 1)
	pip install $(pkg) && pip freeze > requirements.txt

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
