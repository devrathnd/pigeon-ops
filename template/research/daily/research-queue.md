# Research queue — web lookups proposed by the daily digest

Workflow:

1. Daily digest runs **append** research questions here with status `proposed`.
   They never browse.
2. The owner approves — all of them ("research the queue") or picks items
   ("research 3, 8, 15" — the numbers shown in the digest summary).
   The main agent marks them `approved`.
3. The **main agent** spawns a fresh sub-agent with this one-liner:
   *"Read `research/daily/RESEARCH-PROMPT.md` and execute it for item(s) <IDs>."*
   The sub-agent uses the browser/browse MCP, writes
   `research/daily/research-brief-YYYY-MM-DD.md`, and marks each item
   `doing` → `done (brief: …)` or `blocked — reason`.
4. The main agent relays a ≤10-line summary, merges the findings into the right research
   files (`prospects.md`, `expansion.md`, `customers.md` …) with source URLs and date
   checked, and surfaces each brief's **Actionable todo** as a proposed todo in the next
   digest's Suggested next actions (and ACTION REQUIRED once confirmed). Every brief must
   answer the growth question: who else can buy the same, do we already sell them,
   efficiency/new opportunity.

Statuses: `proposed` → `approved` → `doing` → `done` | `blocked — reason`

## Queue

| # | Question | Why / evidence | Findings → | Status |
|---|---|---|---|---|
| _1_ | _Question_ | _Why now + evidence_ | _file_ | _proposed_ |
