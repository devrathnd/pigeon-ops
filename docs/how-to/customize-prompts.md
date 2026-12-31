# Customize prompts and config

All workspace behaviour lives in plain files you can edit in your private workspace.

## Where things live

- **Daily workflow** — `research/daily/PROMPT.md`. Steps 1–12, the full digest template
  and the email format. The email format section is the **single source of truth**; edit
  it there, not in day files.
- **Research sub-agent** — `research/daily/RESEARCH-PROMPT.md`.
- **Research control session** — `research/daily/RESEARCH-CONTROL.md`.
- **Workspace agent rules** — `AGENTS.md` at the workspace root.
- **Learned patterns** — `research/daily/lessons.md` (prune/merge when it gets long).

## Config values

The table near the top of `PROMPT.md` holds thresholds and caps:

| Setting | Meaning |
|---|---|
| `THREAD_CAP_PER_DAY` | Max threads processed per calendar day |
| `DEDUPE_LOOKBACK_DAYS` | Days of `recent_threads` kept in `state.json` |
| `BODY_FETCH_BATCH` | Threads fetched per sequential batch |
| `MAX_LESSONS` | Soft limit for `lessons.md` |
| `EMAIL_ENABLED` | Whether to create the daily email draft |
| `EMAIL_ACTION_CAP` | `none` = list all actions, or a numeric cap |
| `ACTION_IDLE_DAYS` / `WAITING_IDLE_DAYS` | Idle days before roll-off warning |
| `RECEIVED_VISIBLE_DAYS` | Days a received payment stays in the normal flow |

Change the values directly in the table; keep the surrounding instructions consistent.

## Changing the email format

1. Edit the `email format` section in `PROMPT.md` (subject, header, sections, HTML
   skeleton, disclaimer).
2. If you add/remove a counted section, update the `digest_marks.py` `FIELDS` mapping in
   `scripts/digest_marks.py` (or keep rows in `actions` / `waiting` / `money`) and the
   `email_items.json` schema.
3. Update `research/daily/README.md` and `AGENTS.md` if the section names change.
4. Record schema/format changes in `docs/adr/` if you contribute them back to the kit.

## Placeholders (kit authors)

The template uses placeholders filled by `init_workspace.py`:

| Placeholder | Filled from |
|---|---|
| `__WORKSPACE_NAME__` | `--name` |
| `__SUBJECT_PREFIX__` | `--subject-prefix` (default: `<name> daily`) |
| `__MAILBOX__` | `--mailbox` |
| `__DRAFT_FROM__` | `--draft-from` (default: `--mailbox`) |
| `__DIGEST_TO__` | `--to` (default: `--mailbox`) |
| `__TIMEZONE__` | `--timezone` |
| `__TZ_LABEL__` | `--tz-label` |
| `__CURRENCY__` | `--currency` |

To add one: add it to `template/` files and to `replacements()` in
`scripts/init_workspace.py`, then add it to the tests. `tests/test_init_workspace.py`
fails if a placeholder is left unfilled.

## Template vs workspace

If you change prompts in your private workspace and want to share the generic
improvement, do **not** copy the whole file. Port the generic change into `template/` in
the kit, replacing real names/addresses/examples with synthetic ones or placeholders.
See [update-the-kit](update-the-kit.md).
