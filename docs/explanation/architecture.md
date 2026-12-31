# Architecture

PigeonOps is a **workspace kit**, not an application. The kit holds a generic template and
two stdlib helpers; a user stamps a private workspace; their own AI agent runs the prompts
with a Gmail MCP connection. There is no server, database, daemon or package to install.

## Components

```text
pigeon-ops (public kit)
├── template/                 copied to a private workspace by init_workspace.py
│   ├── AGENTS.md             workspace rules for the agent
│   ├── .gitignore            secrets/local config
│   └── research/
│       ├── products.md, demand.md, customers.md, expansion.md,
│       ├── prospects.md, outreach.md, queries.md
│       ├── customer-registry.csv
│       └── daily/
│           ├── PROMPT.md     daily digest + email format (single source of truth)
│           ├── RESEARCH-PROMPT.md, RESEARCH-CONTROL.md, README.md
│           ├── lessons.md, research-queue.md, research-todos.md
│           └── state.example.json, email_items.example.json
├── scripts/
│   ├── init_workspace.py     template -> private workspace, fills placeholders
│   ├── digest_marks.py       NEW/UPDATED diff of email_items.json
│   ├── research_todos.py     research briefs -> research-todos.md
│   └── guard-no-private-data.sh
├── docs/  examples/  tests/
```

A private workspace: `research/` (data + prompts) and `scripts/` (the two helpers). All
state is plain JSON/Markdown in the workspace; nothing leaves the machine except the
agent's Gmail MCP calls.

## Daily flow

1. **Watermark** — read `state.json` (`covers_until`); process missed local calendar days
   oldest-first.
2. **Scan** — inbox + sent searches for each day (sequential, quota-aware), dedupe by
   thread ID + latest message timestamp against `recent_threads`, cache `viewUrl` links.
3. **Triage** — classify from list data; fetch bodies only for actionable threads.
4. **Cross-reference** — product vocabulary (`products.md`) and customer registry.
5. **Write day digest** — `research/daily/<date>.md` with executive snapshot, actions,
   waiting, money, growth signals, evidence (thread ID/sender/date).
6. **Growth lens** — extract product gaps, repeat demand, segments, capability gaps,
   pricing/lead-time signals; append web questions to `research-queue.md` as `proposed`.
7. **Checkpoint** — update `state.json` after each day so a mid-run 429/timeout is
   recoverable.
8. **Email draft** — `email_items.json` staging → `digest_marks.py` diff → five-section
   `__WORKSPACE_NAME__ DAILY` HTML + plain-text draft (`BRIEF`, `ACTION REQUIRED`,
   `WAITING FOR OTHERS`, `MONEY & ORDERS`, `WILL STOP TRACKING TOMORROW`), created in the
   draft mailbox to `__DIGEST_TO__`. Never sent.
9. **Research pipeline** — owner approves queue items; a fresh sub-agent follows
   `RESEARCH-PROMPT.md`, writes `research-brief-YYYY-MM-DD.md`; main session merges into
   research files and runs `research_todos.py`.

## Design rules

- **Files are the interface.** All state and knowledge are Markdown/JSON/CSV so they are
  diffable, portable and owned by the user.
- **Agent runtime agnostic.** Prompts describe behaviour and file formats, not a specific
  runtime's internals; optional conveniences (tabs/sub-agents) are described generically.
- **Helpers stay tiny and stdlib-only.** Two scripts parse JSON/Markdown; no dependencies
  to install in a workspace.
- **Auditability.** Every digest item carries evidence; change pills come from a stable
  snapshot; state changes are checkpointed per day.
- **Two lenses.** Operations (what happened / what to do) and growth (what the mail
  reveals about demand and opportunity) every run.
- **Human in the loop.** Drafts only, suggest-only research edits, explicit approval for
  web research.
- **Public kit vs private data.** `template/` is generic; users instantiate a private
  workspace; the kit's guard/tests keep real data out.

## Decisions

- [0001 — name and positioning](../adr/0001-positioning-and-name.md)
