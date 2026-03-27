.PHONY: install dev test lint format help

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'

install: ## Install all dependencies via Poetry
	poetry install

dev: ## Run development server with hot-reload
	poetry run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

test: ## Run test suite
	poetry run pytest tests/ -v

lint: ## Lint code with ruff (if installed)
	poetry run ruff check app/ tests/

format: ## Format code with ruff (if installed)
	poetry run ruff format app/ tests/

shell: ## Open Poetry shell
	poetry shell
