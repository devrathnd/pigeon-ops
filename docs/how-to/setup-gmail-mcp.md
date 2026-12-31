# Set up a Gmail MCP connection

PigeonOps does not ship or proxy a Gmail connection. It relies on your agent runtime and a
Gmail MCP server you configure yourself, so credentials never live in this repository.

## What you need

- A Gmail MCP server/tool your agent runtime supports. Google offers a Gmail MCP server,
  and several community MCP servers provide search/read/draft tools.
- OAuth consent for the account(s) you use:
  - **Read scope** for the mailbox the digest scans (`--mailbox`).
  - **Read + compose scope** for the mailbox that holds the draft (`--draft-from`).
  - Do **not** grant send-only/unrestricted scopes unless you have a separate workflow
    that needs them; the prompts only call search, read, list drafts and create/update
    draft tools.
- Two connection names in your agent runtime if you use different accounts (for example
  `gmail_info` for the shared inbox, `gmail` for your own). The workspace prompt refers to
  mailboxes by address, not by connection name, so either setup works.

## Suggested setup

1. Follow your MCP server's docs to create an OAuth client and obtain the Gmail scopes.
2. Register the MCP connection in your agent runtime config (for OpenCode this is usually
   `opencode.jsonc`; other runtimes have their own config).
3. Authorise the connection once and verify you can list labels or search threads from a
   test session.
4. Test **draft creation** in a scratch thread: ask the agent to call `create_draft` to a
   test recipient and confirm no mail is sent. Delete the test draft.
5. Keep the config and any client secret files out of version control. In this kit and in
   the workspace template they are gitignored; never copy them into the public repo.

## Safety rules the workspace relies on

- The agent may only **create/update drafts**; it must never call send, trash, label or
  modify tools. Keep the MCP connection's scope minimal and review tool permissions in
  your runtime if it supports allow-lists.
- Before creating or recreating any draft, the workspace asks the agent to check
  `in:sent to:<address>` so a duplicate is never created.
- Gmail MCP has a **per-minute query-cost quota**. The prompt tells the agent to run
  searches sequentially (≤10–15 per minute); parallel bursts can return HTTP 429.

## Troubleshooting

- **401/403 / consent screen:** re-authorise the connection in your runtime; ensure the
  compose scope was granted for the draft mailbox.
- **429 errors:** pause and resume in smaller batches; the digest checkpoints each day in
  `state.json`, so a retry does not lose completed days.
- **Wrong mailbox:** check which account each connection points at; the digest records
  the scanned mailbox in `state.json` (`mailbox`) and each digest's frontmatter.
