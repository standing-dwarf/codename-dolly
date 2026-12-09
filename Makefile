.PHONY: setup test sync-tokens

setup:
	uv sync --locked
	uv run --locked pre-commit install

test:
	uv run python -m unittest discover -s tests

sync-tokens:
	uv run python scripts/sync_tokens.py
