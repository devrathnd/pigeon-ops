# Prior art

Checked on GitHub while naming and scoping this project (December 2026). The space has
many useful projects; PigeonOps sits at a different point: an **agent-runtime-agnostic
workspace kit** for stateful business inbox operations + growth research, kept as plain
Markdown files.

| Project | What it is | How PigeonOps differs |
|---|---|---|
| [Inbox Zero](https://github.com/elie222/inbox-zero) | Full open-source AI email assistant app (Next.js monorepo, Gmail/Outlook, triage/drafts/cleanup) | PigeonOps is not an app or hosted service; it is a prompt + Markdown workspace kit you run with your own agent + Gmail MCP |
| [summermail](https://github.com/wanleung/summermail) | Self-hosted Gmail daily digest service with local LLM scoring + web dashboard | PigeonOps keeps multi-day commitments/money state and a research pipeline; no dashboard or service |
| [ghostmail](https://github.com/mattmaas/ghostmail) | Local-first Gmail triage daemon with daily digest draft; stale items auto-resolve after 14 days | PigeonOps runs agent-side, not as a daemon; tracks actions/waiting/money with roll-off warnings and change pills |
| [email-triage-agent](https://github.com/JafarBanar/email-triage-agent) | Claude API email triage agent: classify, draft replies for approval, Markdown daily digest, never sends | PigeonOps adds a persistent, cross-day operational ledger + research memory and is runtime-agnostic (prompts + files, not a Python app) |
| [inbox-zero-agent](https://github.com/priyadip/inbox-zero-agent) | Self-hosted agent extracting obligations/deadlines/tasks and reminders | PigeonOps is a workspace template for any agent, with digest/email formats and a growth research loop |
| [hermes-email-brain](https://github.com/tonbistudio/hermes-email-brain) | Small prompt/script kit filing Gmail into graph-linked Markdown digest pages | Similar minimal form; PigeonOps focuses on operations ledger, money/orders, roll-off and research pipeline rather than graph notes |
| [gmail-to-obsidian](https://github.com/jacobfarkas/gmail-to-obsidian) | Export Gmail threads to Markdown + Claude todo extraction | PigeonOps does not export mail threads; it reads with Gmail MCP and maintains stateful digests/research files |
| [work-vault](https://github.com/lukeinglis/work-vault) | Obsidian + Claude Code work vault templates, scripts and MCP setup | PigeonOps is mail-operations specific and ships a `template/` + init script plus tested helpers/guard |
| [orbit](https://github.com/tobiaswuerth/orbit) | Local-first personal CRM MCP server keeping Markdown notes | PigeonOps is not an MCP server; it is a prompt/workspace kit with daily digest and growth research |
| [morning-brief](https://github.com/DanisHack/morning-brief) | Minimal Claude Code skill: one-shot read-only brief from Calendar/Gmail | PigeonOps keeps state across days, tracks obligations/money and drafts the email |
| Gmail MCP servers (Google's official + community) | Read/search/draft Gmail via MCP | PigeonOps deliberately does not ship one; bring your own connection |

**Commodity (not claims of novelty):** Gmail MCP servers, daily LLM summaries,
Telegram/Slack delivery, label/sort/cleanup and plain Markdown export.

**Our distinct combination:** agent-runtime-agnostic workspace kit; stateful multi-day
operations ledger (ACTION/WAITING/MONEY, aging, roll-off, NEW/UPDATED pills); operations
+ growth dual lens with approval-gated research sub-agent and todos; B2B/SME vocabulary
(quotes, POs, payments, bids); explicit draft-only + untrusted-email safety model.

See also [0001 — name and positioning](../adr/0001-positioning-and-name.md).
