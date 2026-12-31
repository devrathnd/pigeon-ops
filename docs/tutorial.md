# Tutorial: from zero to a first digest

This tutorial takes about ten minutes and assumes you already have an AI agent runtime
that can drive tools (for example OpenCode, Claude Code or Codex) and a Gmail MCP
connection. It uses fictional `acme.example` mailboxes — replace them with yours.

## 1. Get the kit and create a private workspace

```bash
git clone https://github.com/devrathnd/pigeon-ops.git
cd pigeon-ops

python3 scripts/init_workspace.py ../my-workspace \
  --name "Acme Traders" \
  --mailbox info@acme.example \
  --draft-from owner@acme.example \
  --to info@acme.example \
  --timezone Asia/Kolkata --tz-label IST --currency "₹"
```

`init_workspace.py` copies `template/` into `../my-workspace`, fills every placeholder,
and copies the helper scripts into `my-workspace/scripts/`. It refuses to write into a
non-empty directory.

Keep `my-workspace` **private**: run `git init` there, or leave it local. Never push real
workspace data to the public kit.

## 2. Connect your Gmail MCP

Configure two connections (they can be the same account if you prefer):

- **scan mailbox** (`--mailbox`): read access to the inbox you want the digest to read.
- **draft mailbox** (`--draft-from`): read + compose, to create the daily email draft to
  `--to`. Compose scope is required for `create_draft`/`update_draft`; the agent is
  instructed never to send.

Setup differs per runtime and MCP server — see
[setup-gmail-mcp](how-to/setup-gmail-mcp.md). Keep OAuth files and client secrets out of
git (`opencode.jsonc`, `.env`, token files are gitignored).

## 3. Tell the agent what you sell

Open the workspace in your agent and fill:

- `research/products.md` — product/service list and capability notes.
- `research/customer-registry.csv` — header is ready; add a few known customers (domain,
  organisation) so the digest can say "new" vs "existing".

You can start with minimal lists; the digest still works and the files grow with use.

## 4. Seed the watermark and run

```bash
cd ../my-workspace
cp research/daily/state.example.json research/daily/state.json
# edit covers_until to the start of the window you want scanned, e.g. 2026-01-01T00:00:00+00:00
```

Ask your agent:

> run the digest now

It reads `research/daily/PROMPT.md`, scans mail since `covers_until`, writes
`research/daily/<YYYY-MM-DD>.md`, updates `state.json`, writes
`research/daily/email_items.json`, and creates a **draft** in the draft mailbox using the
five-section format. Review the draft in Gmail; the agent never sends it.

If you want to start today without a backfill, set `covers_until` to your local start of
today (or yesterday evening); on the first day there are no NEW/UPDATED pills.

## 5. Where to go next

- Browse the synthetic outputs: [digest day](../examples/digest-2026-01-15.md),
  [email draft](../examples/email-2026-01-15.html) and
  [research brief](../examples/research-brief-2026-01-15.md).
- Schedule the weekday run: [schedule-weekday-automation](how-to/schedule-weekday-automation.md).
- Tweak the format and thresholds: [customize-prompts](how-to/customize-prompts.md).
- Look up helpers and schemas: [reference](reference/cli.md) and
  [schemas](reference/schemas.md).
- Understand the design and safety: [architecture](explanation/architecture.md) and
  [threat model](explanation/threat-model.md).
