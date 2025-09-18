default:
	@just --list --list-submodules

run:
	uv run pythonzaragozabot

test:
	uv run pytest -vv -x tests

format:
	uv run ruff format

lint:
	uv run ruff check --fix

type-check:
	uv run ty check
