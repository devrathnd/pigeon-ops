# 0001 — Use uv and the src layout

- Status: accepted
- Date: 2026-12-31
- Deciders: Devrath N D

## Context and problem statement

The project needs a dependency and environment tool that is simple to bootstrap, fast,
reproducible and standard in 2026, and a package layout that makes tests run against the
installed package rather than the working directory.

## Considered options

- pip + `requirements.txt` + top-level package
- Poetry
- uv + `pyproject.toml` + `src/` layout (chosen)

## Decision outcome

Use **uv** for Python versions, dependency resolution, locking, build and publish
(`uv_build` backend, `uv.lock` committed) and keep the package under `src/`.

- `setup.sh` installs uv if it is missing, so contributors only need `python3` and
  `curl`.
- Tests import the installed package, so missing files or dependencies fail locally
  instead of in CI.
- `pyproject.toml` follows PEP 621 and works with `pip`, `uv` and `pipx` alike.

## Consequences

- Good: fast, reproducible installs; one tool for lock, build and publish; PyPI Trusted
  Publishing needs no tokens.
- Bad: contributors without uv must let `setup.sh` install it (one extra network step).
- Neutral: `uv.lock` is committed and language-tagged as generated.

## Compliance / verification

`setup.sh` runs `uv sync`; CI uses `astral-sh/setup-uv`; `pyproject.toml` declares the
`uv_build` backend.
