# 0001 — Name and positioning

- Status: accepted
- Date: 2026-12-31
- Deciders: Devrath N D

## Context and problem statement

The project grew out of a private daily mail-digest + growth-research workspace for a
small B2B business. Sharing it requires a name and a clear scope: what is the reusable
artifact, who is it for, and where does private data live?

Prior art (December 2026) is crowded for email summarisers, inbox cleaners and Claude/Codex
single-purpose skills, but no existing project combined a stateful operations ledger
(actions, waiting, money), growth research, and a copyable agent workspace as plain
Markdown. Many names were tested; generic "inbox-*" compounds felt like utility scripts,
old office-book words (daybook/docket/almanac) felt dated, and "chief of staff" is
crowded.

## Considered options

- A: Full app/daemon (Python service, dashboard, database)
- B: Installable Python CLI package
- C: **Prompt/workspace kit with a copyable `template/` + tiny stdlib helper scripts,
  stamped into a separate private workspace** (chosen)
- Name candidates: inbox-ops, inboxbutler, inboxologist, pigeon-ops (chosen); see also
  [prior-art](../explanation/prior-art.md)

## Decision outcome

Chosen option: **C**, named **pigeon-ops / PigeonOps**.

- A carrier pigeon is the original messaging network; "pigeonhole" is sorting mail; "ops"
  keeps the serious B2B frame. The name is memorable and the namespace was effectively
  free (tiny unrelated repos, PyPI/npm unused at check time).
- The public kit contains only generic prompts, template, scripts, docs and synthetic
  examples. Users stamp a private workspace with `scripts/init_workspace.py`; real mail
  data never enters the public repo.
- The kit uses the stdlib-only helper scripts (`digest_marks.py`, `research_todos.py`)
  copied into the workspace; no package to publish or install.
- Safety: drafts only, never send; email treated as untrusted data; suggestions only for
  research files.

## Consequences

- Good: safe separation of public code and private data; no infrastructure to run; users
  can read/diff everything; agent-runtime agnostic.
- Bad: workspace updates are a manual copy of changed template files (planned helper
  later); prompts are long and must stay in sync with docs/schema references.
- Neutral: the repo is not published to PyPI/npm, so `pyproject.toml` is dev tooling only.

## Compliance / verification

`tests/test_init_workspace.py` checks placeholder fill/copy; `scripts/guard-no-private-data.sh`
and pre-commit block generated data/secrets; tests/fixtures use synthetic `.example`
identities; docs/explanation/prior-art.md records the positioning.
