# Developer recipes. Install just (https://github.com/casey/just) or run the raw
# commands listed in AGENTS.md / CONTRIBUTING.md.

set shell := ["bash", "-uc"]

# Create/refresh the dev environment and git hooks. The only recipe that may upgrade uv.lock.
install:
    uv sync --group dev
    uv run pre-commit install

# Format, lint (fix in place) and type-check. Rewrites files.
lint:
    uv run ruff format
    uv run ruff check --fix
    uv run mypy

# Read-only twin of `lint`; what CI runs.
lint-ci:
    uv run ruff format --check
    uv run ruff check
    uv run mypy

# Run tests; extra arguments pass through, e.g. `just test -x -k hello`.
test *args:
    uv run pytest {{args}}

# Full test run with coverage; what CI runs.
test-ci:
    uv run pytest --cov --cov-report=term-missing --cov-report=xml

# Build sdist + wheel into dist/.
build:
    uv build
