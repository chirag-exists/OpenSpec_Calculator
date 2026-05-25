.PHONY: help install dev run test lint format check clean

PYTHON ?= python
VENV ?= .venv

# Detect OS to select virtualenv binary directory
ifeq ($(OS),Windows_NT)
    BIN := $(VENV)/Scripts
else
    BIN := $(VENV)/bin
endif

help: ## Show this help
	@echo "Usage: make <target>"
	@echo ""
	@echo "Targets:"
	@echo "  install   Create venv and install dependencies"
	@echo "  dev       Run Flask dev server with debug auto-reload"
	@echo "  run       Run Flask production server"
	@echo "  test      Run test suite"
	@echo "  lint      Lint using ruff"
	@echo "  format    Format using ruff"
	@echo "  check     Run lint and tests"
	@echo "  clean     Remove temporary files and caches"

install: ## Create a venv and install the project
	$(PYTHON) -m venv $(VENV)
	$(BIN)/pip install --upgrade pip
	$(BIN)/pip install -e ".[dev]"

dev: ## Run Flask dev server
	$(BIN)/flask --app app run --debug

run: ## Run Flask server
	$(BIN)/flask --app app run

test: ## Run test suite
	$(BIN)/pytest

lint: ## Lint with ruff
	$(BIN)/ruff check .

format: ## Format with ruff
	$(BIN)/ruff format .

check: lint test ## Run lint -> tests

clean: ## Remove caches
	rm -rf .pytest_cache .ruff_cache
	find . -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
