# AGENTS.md — notes for coding agents

Instructions for AI coding agents working in this repository. Human contributors: see
CONTRIBUTING.md. Keep this file current; update it in the same change whenever a
command, convention or structure below changes.

## What this is

pigeon-ops — Agent-run inbox operations workspace: daily brief, commitments ledger, and growth research in plain Markdown

## Commands

| Task | Command |
|---|---|
| Install / refresh dev environment | `./setup.sh` (creates `.venv`, installs uv if missing, installs git hooks) |
| Run the CLI | `uv run pigeon-ops --help` |
| Tests | `uv run pytest` |
| Lint + format + type-check (fixes in place) | `uv run ruff format && uv run ruff check --fix && uv run mypy` |
| Read-only checks (what CI runs) | `uv run ruff format --check && uv run ruff check && uv run mypy` |
| Build | `uv build` |

Always run the read-only checks before committing; CI runs the same commands on every
pull request.

## Layout

- `src/pigeon_ops/` — the package (src layout). `cli.py` holds the argparse entry
  point (`main`), `run()` returns the exit code. `__version__` comes from package metadata.
- `tests/` — pytest; synthetic fixtures only, never network or real personal data.
- `docs/` — Diátaxis: `tutorial.md`, `how-to/`, `reference/`, `explanation/`, `adr/`.
- `scripts/guard-no-private-data.sh` — pre-commit hook keeping private data out of git.
- `.github/` — issue forms, PR template, CODEOWNERS, Dependabot, CI, release, Scorecard.

## Conventions

- **Conventional Commits** (`feat:`, `fix:`, `docs:`, `chore:` ...), one logical change per
  commit, small commits are fine.
- **Never commit to `main`**; work on `feat/...`, `fix/...` branches. Never push unless the
  human asks.
- **Never put personal data, tokens or real API responses in the repository.** Use
  synthetic fixtures under `tests/fixtures/`. Never print real data or tokens into logs,
  commits or prompts.
- **CLI rules**: every command has `--help`; `--json` wherever the output is data;
  `--quiet`/`--verbose`; `--no-color`; exit codes `0` ok, `1` runtime error, `2` usage.
  No interactive prompts unless the command is explicitly interactive (like `init`).
- **Dependencies**: keep them few. Runtime dependencies need a justification in the PR.
- **Schema or format changes**: record them as an ADR in `docs/adr/` (copy
  `docs/adr/template.md`) and update `docs/reference/`.
- **Security**: follow `docs/explanation/threat-model.md`; anything touching tokens,
  file paths or network calls deserves a test.

## AI-assisted work

Disclose AI assistance in every pull request: tool, model and what it did. The human
author must review and be able to explain every change. Never list an AI as author or
co-author; an `Assisted-By: <tool/model>` commit trailer is welcome.

## When you are done

Summarise what changed, which files, what was tested, and what you deliberately left out.
