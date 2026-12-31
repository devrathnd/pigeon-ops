# Daily mail digest — __MAILBOX__

One Markdown file per day summarising mailbox traffic, in an Obsidian-friendly format
(frontmatter, #tags, [[wikilinks]]). This workspace folder is the vault.

- **Trigger:** manual ("run the digest now" — the owner's request) or a weekday automation
  calling the same prompt. See `PROMPT.md`.
- **Daily email:** each run ends with a **__WORKSPACE_NAME__ DAILY draft in
  __DRAFT_FROM__** addressed to **__DIGEST_TO__** — five sections after the header:
  `1. BRIEF` (counts line only) · `2. ACTION REQUIRED` · `3. WAITING FOR OTHERS` ·
  `4. MONEY & ORDERS` · `5. WILL STOP TRACKING TOMORROW` — compact tables, customer names
  clickable to their source thread (`viewUrl`), priorities 🔴 Critical / 🟠 High /
  🟢 Normal, deadlines `DD Mon YYYY`. Format lives in `PROMPT.md` → "email format" (single
  source of truth). Full detail stays in `research/daily/<date>.md`, linked from the
  header. The agent never sends — the owner reviews and sends the draft.
- **Watermark:** `state.json` — never hand-edit unless recovering from a crash. Everything
  before `covers_until` is already digested; missed days self-catch-up on the next run
  (one file per calendar day, oldest first).
- **Cap:** `THREAD_CAP_PER_DAY` in `PROMPT.md`.
- **Rules memory:** `lessons.md` — noise/customer patterns learned as runs accumulate; each
  rule carries an evidence thread ID.
- **Scope:** read-only. The digest never sends, labels or trashes mail, and never edits the
  registry/demand research files — suggestions only.
- **Same-day rerun:** updates the existing day file in place, never duplicates.
- **Research queue:** `research-queue.md` — web-research questions proposed by digests
  (status `proposed`), listed with numbers in the daily report for approval. On "research
  N, M" the main agent marks them `approved` and spawns a fresh sub-agent following
  `RESEARCH-PROMPT.md`; it writes `research-brief-YYYY-MM-DD.md`, updates the queue status,
  and the main session relays the summary then merges findings into the research files
  with source URLs.
- **Research todos:** `research-todos.md` — auto-generated from the `Actionable todo:`
  lines of `research-brief-*.md` by `python3 scripts/research_todos.py` (idempotent; edit
  Status to `done`/`dropped`). Research pipeline only — digest runs refresh it but do NOT
  add rows to the daily email unless the owner explicitly asks.
- **Change pills:** `email_items.json` stores normalized daily rows (actions/waiting/money
  with stable ids); `python3 scripts/digest_marks.py [prev] [today]` diffs two days. Rows
  added → green `NEW` pill; same id with changed content/deadline/status → amber `UPDATED`
  pill; priority-only and age-only changes are NOT marked (`PROMPT.md` → Change pills).

## Seed

Copy `state.example.json` to `state.json`, then set `covers_until` to the timestamp just
before the first day you want scanned (for a full backfill, start a few days back; for a
fresh start, yesterday evening). The first run establishes the baseline; NEW/UPDATED pills
start from the second day.
