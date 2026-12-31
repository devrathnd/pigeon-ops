# Command reference

PigeonOps is not an installed package; the commands are Python scripts run from the kit
root (or from a workspace's `scripts/` directory). All accept `--help`.

## `scripts/init_workspace.py`

Create a new private workspace from `template/`.

```bash
python3 scripts/init_workspace.py TARGET [options]
```

| Option | Required | Default | Meaning |
|---|---|---|---|
| `TARGET` | yes | — | directory to create; must be new or empty |
| `--name` | yes | — | workspace / business display name |
| `--mailbox` | yes | — | mailbox the digest scans |
| `--draft-from` | no | `--mailbox` | mailbox that holds the daily email draft (needs compose) |
| `--to` | no | `--mailbox` | recipient of the daily email draft |
| `--timezone` | no | `UTC` | IANA timezone, e.g. `Asia/Kolkata` |
| `--tz-label` | no | `UTC` | short label used in digests/emails, e.g. `IST` |
| `--currency` | no | `$` | currency symbol/prefix, e.g. `₹` |
| `--subject-prefix` | no | `<name> daily` | text inside `[ ]` in the email subject |
| `-h`, `--help` | no | — | show help |

It copies `template/` + the helper scripts into `TARGET`, replaces all placeholders, and
fails (exit 1) if `TARGET` is non-empty or any placeholder remains unfilled.

## `scripts/digest_marks.py`

Diff two days in `research/daily/email_items.json` and report `NEW` / `UPDATED` / `REMOVED`.

```bash
python3 scripts/digest_marks.py                 # compare the two latest dates
python3 scripts/digest_marks.py 2026-01-14 2026-01-15
python3 scripts/digest_marks.py --root ../my-workspace
```

| Option | Default | Meaning |
|---|---|---|
| `prev`, `cur` | two latest dates | dates to compare (give both or neither) |
| `--root` | parent of `scripts/` | workspace root containing `research/daily/email_items.json` |

Comparisons (see `template/research/daily/PROMPT.md` → "Change pills"):

- `actions`: `action`, `deadline` (priority and `Nd` age are ignored)
- `waiting`: `waiting_for`, `next_follow_up` (age ignored)
- `money`: `group`, `amount`, `reference`, `next_action` (a trailing `(§N)` is ignored)

Exit codes: `0` ok, `1` missing file or not enough dates, `2` usage.

## `scripts/research_todos.py`

Collect `Actionable todo:` (or legacy `Next action:`) lines from
`research/daily/research-brief-*.md` into `research/daily/research-todos.md`.

```bash
python3 scripts/research_todos.py
python3 scripts/research_todos.py --root ../my-workspace
```

| Option | Default | Meaning |
|---|---|---|
| `--root` | parent of `scripts/` | workspace root containing `research/daily/` |

Idempotent: re-running refreshes rows from briefs while preserving existing `open` /
`done` / `dropped` statuses. Exit codes: `0` ok, `1` `research/daily` missing.

## `scripts/guard-no-private-data.sh`

Pre-commit hook for the public kit only (not copied into workspaces by init). Checks the
filenames passed by pre-commit (or, with no arguments, staged paths from
`git diff --cached --name-only`) and exits `1` if a path looks like private data, secrets or
generated workspace files; synthetic paths under `tests/fixtures/`, `docs/examples/` and
`examples/` are allowed. CI also runs it on every tracked file together with gitleaks. Run
it manually with `bash scripts/guard-no-private-data.sh <files...>` or via
`uv run pre-commit run --all-files`.

## Doctor / development commands

| Task | Command |
|---|---|
| Tests | `uv run pytest` |
| Read-only checks (CI) | `uv run ruff format --check && uv run ruff check && uv run mypy` |
| Refresh dev env + hooks | `./setup.sh` |
