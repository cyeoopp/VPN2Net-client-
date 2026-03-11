PYTHON ?= python3

.PHONY: install run-server run-client-help test

install:
	$(PYTHON) -m pip install -r requirements.txt

run-server:
	cd apps/control-server && PYTHONPATH=../.. uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

run-client-help:
	cd apps/client-agent && PYTHONPATH=../.. $(PYTHON) -m agent.main --help

test:
	pytest -q
