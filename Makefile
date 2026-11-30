PY ?= python3
UID := $(PY) -m ui_intel
export PYTHONPATH := engine

.PHONY: install build validate test eval sync check tokens browser clean

install:
	$(PY) -m pip install -e ".[dev,image]"

build:
	$(UID) build --vector

validate:
	$(UID) validate --strict

test:
	$(PY) -m pytest -q

eval: build
	$(PY) evals/run.py

sync:
	$(UID) sync-skill

tokens:
	$(UID) build --export-tokens

browser: build
	$(PY) tools/catalog-browser/build.py

check: validate test eval
	$(UID) sync-skill --check

clean:
	rm -rf dist .pytest_cache engine/*.egg-info
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
