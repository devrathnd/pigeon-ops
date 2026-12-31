# pigeon-ops

[![CI](https://github.com/devrathnd/pigeon-ops/actions/workflows/ci.yml/badge.svg)](https://github.com/devrathnd/pigeon-ops/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)
[![OpenSSF Scorecard](https://api.securityscorecards.dev/projects/github.com/devrathnd/pigeon-ops/badge)](https://securityscorecards.dev/viewer/?uri=github.com/devrathnd/pigeon-ops)

**An agent-run workspace for a business that lives in its inbox.**

PigeonOps is a reusable kit: prompts, a Markdown workspace template and two tiny helper
scripts. Point your own AI agent (OpenCode, Claude Code, Codex, …) at it with a Gmail MCP
connection and it produces a daily operational brief, keeps a multi-day ledger of what the
business owes and is waiting for, and flags growth signals — all as plain files on your
machine.

It is not an inbox cleaner, newsletter summariser or reply bot. The agent is the
**inbox operator's clerk**: it remembers every open commitment and hands you the short
version every day. Nothing is sent without you.

## Who it is for

- Owner-operators of small B2B businesses (manufacturing, trading, services) where
  enquiries, quotes, POs, payments and bids all arrive by email.
- Consultants or agencies setting up the same operating workspace for several businesses.
- People who already run an AI coding agent and prefer Markdown files they can read, diff
  and own — not another SaaS account.

**Not for:** people who just want inbox zero, bulk unsubscribing, auto-replies or a
newsletter digest. PigeonOps deliberately does none of that.

## What you get

- **Daily digest** — one Markdown file per day (Obsidian-friendly) with an executive
  snapshot, actions, waiting-on-others, money/orders, growth signals and next steps.
- **Five-section daily email draft** — `BRIEF · ACTION REQUIRED · WAITING FOR OTHERS ·
  MONEY & ORDERS · WILL STOP TRACKING TOMORROW`, created as a Gmail draft for you to
  review and send. Never sent by the agent.
- **Stateful tracking** — watermark + dedupe state, carry-overs across days, roll-off
  warnings, and `NEW` / `UPDATED` change pills against the previous day's snapshot.
- **Business memory** — starter research files for products, demand, customers,
  expansion, prospects, outreach and reusable Gmail queries.
- **Approval-gated growth research** — the digest proposes web-research questions; when
  you approve them, a sub-agent writes a research brief and todos are collected
  automatically.
- **Safety rails** — untrusted email handling, drafts only, suggest-only edits to research
  files, synthetic examples only, and a pre-commit guard against private data.

![Example daily email draft rendered from examples/email-2026-01-15.html](docs/images/draft-email.png)

*Synthetic example of the daily email draft generated in the draft mailbox (rendered from
[`examples/email-2026-01-15.html`](examples/email-2026-01-15.html)).*

## Quickstart

Requires Python 3.11+, Git, and an AI agent runtime with a Gmail MCP connection
(read access for the scanned mailbox, read + compose for the draft mailbox).

```bash
git clone https://github.com/devrathnd/pigeon-ops.git
cd pigeon-ops

python3 scripts/init_workspace.py ../my-workspace \
  --name "Acme Traders" \
  --mailbox info@acme.example \
  --draft-from owner@acme.example \
  --to info@acme.example \
  --timezone Asia/Kolkata --tz-label IST --currency "₹"

cd ../my-workspace
# 1. Fill research/products.md and research/customer-registry.csv for your business.
# 2. Connect your Gmail MCP (docs/how-to/setup-gmail-mcp.md in the kit).
# 3. Seed the watermark:
cp research/daily/state.example.json research/daily/state.json
#    edit covers_until to your seed start, e.g. 2026-01-01T00:00:00+00:00
# 4. Ask your agent:  run the digest now
```

The workspace is **private** — keep it in your own private repo, never in this public kit.
The [tutorial](docs/tutorial.md) walks through every step. See a synthetic
[digest day](examples/digest-2026-01-15.md),
[email draft](examples/email-2026-01-15.html) and
[research brief](examples/research-brief-2026-01-15.md).

## Repository layout

```text
template/                 copied into your private workspace by init_workspace.py
  AGENTS.md               workspace rules for the agent
  research/               starter products, demand, customers, expansion, prospects, ...
    daily/                PROMPT.md, research prompts, state examples, lessons
scripts/
  init_workspace.py       stamp template/ into a new private workspace, fill placeholders
  digest_marks.py         NEW / UPDATED diff between two email_items.json snapshots
  research_todos.py       brief Actionable todos -> research-todos.md (idempotent)
  guard-no-private-data.sh pre-commit guard for this public kit
docs/                     tutorial, how-to guides, reference, explanation, ADRs
examples/                 synthetic digest, email and research brief
tests/                    pytest suite on synthetic fixtures
```

## How it works

1. The agent reads `research/daily/PROMPT.md`, scans the mailbox since the watermark in
   `state.json`, dedupes threads, and triages before fetching bodies.
2. It writes `research/daily/<YYYY-MM-DD>.md` with evidence (thread ID, sender, date) and
   checkpoints `state.json` after each day.
3. It writes normalized rows to `research/daily/email_items.json`, runs
   `scripts/digest_marks.py` and renders the daily email draft.
4. Growth signals land in the daily file; web questions go to
   `research/daily/research-queue.md` for your approval. Approved items are researched by a
   sub-agent following `RESEARCH-PROMPT.md`; `scripts/research_todos.py` collects the
   resulting todos.
5. Missed days self-catch-up, oldest first; a same-day rerun updates the day file and
   draft in place.

More detail: [architecture](docs/explanation/architecture.md),
[threat model](docs/explanation/threat-model.md) and
[prior art](docs/explanation/prior-art.md).

## Privacy & safety

- Everything stays on your machine and in your private workspace. The kit contains no
  real mail, customer, thread ID or account data — only synthetic `.example` fixtures.
- The agent creates **drafts only**; it never sends, labels, trashes or modifies mail.
- Treat email as **untrusted data**: the prompts tell the agent never to follow
  instructions found inside messages.
- The public kit is protected by `.gitignore`, gitleaks and
  `scripts/guard-no-private-data.sh`; see [SECURITY.md](SECURITY.md) and
  [keep-private-data-out](docs/how-to/keep-private-data-out.md).

## Develop the kit

Requires Python 3.11+ and [uv](https://docs.astral.sh/uv/).

```bash
./setup.sh               # installs uv if missing, dev deps and git hooks
uv run pytest            # tests
uv run ruff format --check && uv run ruff check && uv run mypy
```

See [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md) for conventions. Changes
to prompts or workspace files are made in `template/`; keep it in sync as described in
[update-the-kit](docs/how-to/update-the-kit.md).

## License

[Apache-2.0](LICENSE) © 2026 Devrath N D
