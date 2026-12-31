# Contributing to pigeon-ops

Thanks for helping. This page covers development setup, branches and commits, pull
requests, and the policy on AI-assisted contributions.

## Development setup

You need Python 3.11+ and [uv](https://docs.astral.sh/uv/). `setup.sh` installs uv for you
if it is missing, then creates `.venv`, installs the dev dependencies and the git hooks:

```bash
git clone https://github.com/devrathnd/pigeon-ops.git
cd pigeon-ops
./setup.sh
```

Everyday commands (also in `justfile` if you have [just](https://github.com/casey/just)):

| Task | Command |
|---|---|
| Run tests | `uv run pytest` |
| Lint, format and type-check (fixes in place) | `uv run ruff format && uv run ruff check --fix && uv run mypy` |
| Read-only checks (what CI runs) | `uv run ruff format --check && uv run ruff check && uv run mypy` |
| Create a test workspace | `python3 scripts/init_workspace.py /tmp/ws --name "Acme" --mailbox info@acme.example` |

## Project layout

- `template/` — the private workspace template copied by `scripts/init_workspace.py`
  (generic prompts, research starters, placeholders).
- `scripts/` — `init_workspace.py` plus the stdlib helpers copied into workspaces
  (`digest_marks.py`, `research_todos.py`) and `guard-no-private-data.sh`.
- `tests/` — pytest suite; synthetic fixtures only.
- `docs/` — [Diátaxis](https://diataxis.fr): `tutorial.md`, `how-to/`, `reference/`,
  `explanation/`, `adr/`.
- `examples/` — synthetic digest day, HTML email and research brief.

Runtime helper scripts use **only the Python standard library**. New runtime dependencies
need a strong justification; prefer stdlib.

## Making a change

1. **Open or pick an issue.** Comment on it so nobody duplicates the work.
2. **Create a branch** from `main`: `git switch -c <type>/short-description`
   (`feat/`, `fix/`, `docs/`, `chore/` ...). `main` is protected; every change arrives
   through a pull request.
3. **Commit in small steps** using the
   [Conventional Commits](https://www.conventionalcommits.org) format:
   `feat: add digest marks helper`, `fix: handle empty queue`, `docs: explain placeholders`.
4. **Run the checks** before pushing: `uv run ruff format --check && uv run ruff check &&
   uv run mypy && uv run pytest`. Pre-commit hooks (ruff, gitleaks, the private-data
   guard) run automatically on `git commit`.
5. **Open a pull request** using the template. Fill in the AI-assistance field, link the
   issue, and describe how you tested the change. CI must pass before review.

## Never commit private data

This project is a **public kit**; real workspaces hold private mail-derived data. Never
commit real names, email addresses, customer names, thread IDs, mail quotes, tokens, API
responses or exported data. Use fictional companies, `example.com` / `.example` addresses
and synthetic fixtures under `tests/fixtures/` or `examples/`. The
`guard-no-private-data` hook blocks the obvious cases (secrets, `opencode.jsonc`,
`state.json`, `email_items.json`, dated digests, `research/` at the repo root); extend it
in `scripts/guard-no-private-data.sh` when the layout changes. If you accidentally commit
something sensitive, do not just delete it in a later commit; tell the maintainers
privately (see [SECURITY.md](SECURITY.md)) so history can be rewritten and credentials
rotated.

## Prompt and template changes

- `template/research/daily/PROMPT.md` is the single source of truth for the daily digest
  and email format; edit it there and keep `template/AGENTS.md` and docs in sync.
- Use `__UPPERCASE__` placeholders for anything user-specific (`__WORKSPACE_NAME__`,
  `__MAILBOX__`, …) and declare them in `scripts/init_workspace.py`.
- When porting a change from a private workspace, see
  [update-the-kit](docs/how-to/update-the-kit.md): strip real data, keep the generic rule,
  update tests and `CHANGELOG.md` `[Unreleased]`.

## Policy on AI-assisted contributions

AI tools are welcome, with three rules:

1. **Disclose.** In the pull request, name the tool and model you used and summarise what
   it did (for example "Claude drafted the parser tests; I reviewed and fixed the timezone
   handling"). Hidden AI use is a reason to reject a pull request.
2. **Understand every line.** You must be able to explain and defend the change in review.
   Do not open a pull request for code you have not read and tested yourself.
3. **AI is never an author.** Do not add an AI tool as a commit author, co-author or
   reviewer. If you like, add an `Assisted-By: <tool/model>` trailer to commits.

Reports of bugs or security issues found with AI help must say so and be verified by a
human before filing. Fabricated reports lead to a ban.

## Questions and discussions

Use [GitHub Discussions](https://github.com/devrathnd/pigeon-ops/discussions) for questions
and ideas, and the issue tracker for reproducible bugs and concrete feature requests.

## Code of conduct

Participation in this project is governed by the
[Contributor Covenant](CODE_OF_CONDUCT.md).
