# Contributing to pigeon-ops

Thanks for helping. This page covers everything you need to get a change merged:
development setup, branches and commits, pull requests, and the policy on
AI-assisted contributions.

## Development setup

You need Python 3.11+ and [uv](https://docs.astral.sh/uv/). `setup.sh` installs uv for
you if it is missing, then creates `.venv`, installs every dependency and the git hooks:

```bash
git clone https://github.com/devrathnd/pigeon-ops.git
cd pigeon-ops
./setup.sh
```

Everyday commands (also in `justfile` if you have [just](https://github.com/casey/just)):

| Task | Command |
|---|---|
| Run the CLI | `uv run pigeon-ops --help` |
| Run tests | `uv run pytest` |
| Lint, format and type-check (fixes in place) | `uv run ruff format && uv run ruff check --fix && uv run mypy` |
| Read-only checks (what CI runs) | `uv run ruff format --check && uv run ruff check && uv run mypy` |
| Build sdist and wheel | `uv build` |

## Project layout

- `src/pigeon_ops/` is the package (src layout, so tests run against the installed
  package exactly as users get it). `cli.py` is the entry point.
- `tests/` holds the pytest suite. Tests never touch the network or real personal data;
  use synthetic fixtures under `tests/fixtures/`.
- `docs/` follows the [Diátaxis](https://diataxis.fr) structure: `tutorial.md`,
  `how-to/`, `reference/` and `explanation/`; decision records live in `docs/adr/`.
- `scripts/guard-no-private-data.sh` is the pre-commit hook that keeps private data out.

## Making a change

1. **Open or pick an issue.** Comment on it so nobody duplicates the work.
2. **Create a branch** from `main`: `git switch -c <type>/short-description`
   (`feat/`, `fix/`, `docs/`, `chore/` ...). `main` is protected; every change arrives
   through a pull request.
3. **Commit in small steps** using the [Conventional Commits](https://www.conventionalcommits.org)
   format: `feat: add export to csv`, `fix: handle empty input`, `docs: explain the config`.
   The commit type drives the changelog and version bumps.
4. **Run the checks** before pushing: `uv run ruff format --check && uv run ruff check &&
   uv run mypy && uv run pytest`. The pre-commit hooks (ruff, gitleaks, the private-data
   guard) run automatically on `git commit`.
5. **Open a pull request** using the template. Fill in the AI-assistance field, link the
   issue, and describe how you tested the change. CI must pass before review.

## Never commit personal data

This project handles data that must stay private. Never commit real names, email
addresses, dates of birth, tokens, API responses or exported data. If you need a fixture,
record a synthetic one and strip anything identifying. The `guard-no-private-data` hook
blocks the obvious cases (`data/`, `secrets/`, `*.db`, credential files); extend it in
`scripts/guard-no-private-data.sh` when your layout changes. If you accidentally committed
something sensitive, do not just delete it in a later commit; tell the maintainers
privately (see SECURITY.md) so history can be rewritten and credentials rotated.

## Policy on AI-assisted contributions

AI tools are welcome, with three rules:

1. **Disclose.** In the pull request, name the tool and model you used and summarise what
   it did (for example "Claude wrote the first draft of the parser tests; I reviewed and
   fixed the timezone handling"). Hidden AI use is a reason to reject a pull request.
2. **Understand every line.** You must be able to explain and defend the change in review.
   Do not open a pull request for code you have not read and tested yourself.
3. **AI is never an author.** Do not add an AI tool as a commit author, co-author or
   reviewer. If you like, add a `Assisted-By: <tool/model>` trailer to commits.

Reports of bugs or security issues found with AI help must say so and be verified by a
human before filing. Fabricated reports lead to a ban.

## Questions and discussions

Use [GitHub Discussions](https://github.com/devrathnd/pigeon-ops/discussions) for questions and ideas, and the issue
tracker for reproducible bugs and concrete feature requests.

## Code of conduct

Participation in this project is governed by the [Contributor Covenant](CODE_OF_CONDUCT.md).
