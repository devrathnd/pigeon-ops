# AGENTS.md — notes for coding agents

Instructions for AI coding agents working on this repository. Human contributors: see
CONTRIBUTING.md. Keep this file current; update it in the same change whenever a command,
convention or structure below changes.

## What this is

**pigeon-ops** — an agent-run inbox operations workspace kit: generic prompts, a Markdown
workspace template, two stdlib helper scripts, docs and synthetic examples. The repo is
**not** a Python package or a running service; `pyproject.toml` is for dev tooling only.

## Commands

| Task | Command |
|---|---|
| Install / refresh dev environment | `./setup.sh` (creates `.venv`, installs uv if missing, installs git hooks) |
| Tests | `uv run pytest` |
| Lint + format + type-check (fixes in place) | `uv run ruff format && uv run ruff check --fix && uv run mypy` |
| Read-only checks (what CI runs) | `uv run ruff format --check && uv run ruff check && uv run mypy` |
| Scaffold a test workspace | `python3 scripts/init_workspace.py /tmp/ws --name "Acme" --mailbox info@acme.example` |

Always run the read-only checks before committing; CI runs the same commands on every
pull request.

## Layout

- `template/` — source of truth for a private workspace: `AGENTS.md`, `.gitignore`,
  `research/` starters and `research/daily/` prompts/examples. Contains placeholders
  (`__MAILBOX__`, `__WORKSPACE_NAME__`, …) filled by `scripts/init_workspace.py`.
- `scripts/` — `init_workspace.py`; helpers copied into workspaces
  (`digest_marks.py`, `research_todos.py`); `guard-no-private-data.sh` pre-commit guard.
- `tests/` — pytest; synthetic fixtures under `tests/fixtures/`, never real data.
- `docs/` — Diátaxis: `tutorial.md`, `how-to/`, `reference/`, `explanation/`, `adr/`.
- `examples/` — synthetic digest, email and research brief for docs.
- `.github/` — issue forms, PR template, CODEOWNERS, Dependabot, CI, Scorecard.

## Conventions

- **Conventional Commits** (`feat:`, `fix:`, `docs:`, `chore:` ...), one logical change per
  commit, small commits are fine.
- **Never commit to `main`**; work on `feat/...`, `fix/...` branches. Never push unless the
  human asks.
- **Never put personal data, tokens, real emails, real thread IDs or real customer names
  in the repository.** Use synthetic names, `example.com` / `.example` addresses and
  fixtures under `tests/fixtures/` or `examples/`. Public workspace data belongs nowhere
  here: guard catches `state.json`, `email_items.json`, dated digests and secrets.
- **Placeholders**: template files use `__UPPERCASE_NAME__`. Add new placeholders in
  `template/` AND `scripts/init_workspace.py`; `tests/test_init_workspace.py` fails if any
  remain unfilled.
- **Prompt changes**: edit `template/research/daily/PROMPT.md` (email format section is the
  single source of truth). Keep the workspace `AGENTS.md` in sync.
- **Helper scripts**: stdlib only, runnable as
  `python3 scripts/<name>.py [--root DIR]`, exiting `0` ok / `1` error. Prefer paths
  relative to `--root` or the script's parent; add tests with synthetic fixtures.
- **Docs**: update README / docs / CHANGELOG `[Unreleased]` for user-visible changes.
- **Security**: follow `docs/explanation/threat-model.md`; never weaken the drafts-only,
  no-send rule or private-data guard.
- **Dependencies**: keep them few. Runtime helpers must stay on the standard library.

## Keeping template and private workspaces in sync

`template/` is the canonical generic source. When a change lands in a private workspace
first, port only the generic part into `template/` (replace real names/addresses/specs
with synthetic ones or placeholders), run the tests and grep for private terms before
committing. See `docs/how-to/update-the-kit.md`.

## AI-assisted work

Disclose AI assistance in every pull request: tool, model and what it did. The human
author must review and be able to explain every change. Never list an AI as author or
co-author; an `Assisted-By: <tool/model>` commit trailer is welcome.

## When you are done

Summarise what changed, which files, what was tested, and what you deliberately left out.
