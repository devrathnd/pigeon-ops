# Keep the kit updated from a private workspace

PigeonOps is used in two places:

- the **public kit** (this repository) — generic template, prompts, helpers and docs;
- **private workspaces** — created by `init_workspace.py`, holding real data.

When you improve a prompt or workflow in a private workspace, port the generic change
back to the kit. This page is the checklist.

## Mapping

| Private workspace | Kit source |
|---|---|
| `research/daily/PROMPT.md` | `template/research/daily/PROMPT.md` |
| `research/daily/RESEARCH-PROMPT.md` | `template/research/daily/RESEARCH-PROMPT.md` |
| `research/daily/RESEARCH-CONTROL.md` | `template/research/daily/RESEARCH-CONTROL.md` |
| `research/daily/README.md` | `template/research/daily/README.md` |
| `AGENTS.md` | `template/AGENTS.md` |
| `research/*.md` starters | `template/research/*.md` |
| `scripts/digest_marks.py`, `research_todos.py` | kit `scripts/` (copied by init) |

Workspace-only files that must **never** be ported: `state.json`, `email_items.json`,
`lessons.md` real entries, dated digest files, research briefs, registry rows, customer /
prospect / outreach data, thread IDs, OAuth config.

## Checklist for a prompt or template update

1. Edit the generic file in `template/` (or port the generic diff from the workspace).
2. Replace all real names, emails, domains, amounts, thread IDs and product specifics with
   placeholders or synthetic examples. Check placeholders exist in
   `scripts/init_workspace.py`.
3. If the change adds a helper or flag, update `template/` docs, `docs/reference/cli.md`,
   tests and `CHANGELOG.md` `[Unreleased]`.
4. Run the checks:
   ```bash
   uv run ruff format --check && uv run ruff check && uv run mypy && uv run pytest
   # and a leak grep for your private identifiers before opening a PR
   ```
5. Commit to a branch and open a PR. Do not push to `main` directly.

## Updating an existing private workspace

`init_workspace.py` is for creating a new workspace and refuses non-empty targets. To update
an existing workspace with a kit change, copy only the changed template files (for example
`template/research/daily/PROMPT.md` → your workspace's `research/daily/PROMPT.md`) and
re-apply your placeholders/edits. Your data files (`state.json`, digests, research files)
stay untouched. Review the diff before running the next digest.

## Keeping docs in sync

If a change alters the workflow, update the matching doc:

- prompt/email format → `docs/reference/schemas.md`, `research/daily/README.md`
- helper flags → `docs/reference/cli.md`
- safety rules → `docs/explanation/threat-model.md` and `template/AGENTS.md`
- structure/design → `docs/explanation/architecture.md`
