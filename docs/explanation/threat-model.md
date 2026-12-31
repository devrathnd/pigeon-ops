# Threat model

A short, living document. Review it before each release; update it when data flows,
storage locations or network calls change.

## Assets

| Asset | Why it matters | Where it lives |
|---|---|---|
| Mailbox contents (real mail, customer data) | Private; disclosure can be irreversible | User's Gmail account; private workspace on the user's machine |
| Daily digests, state, research files, registry | Business-confidential | Private workspace (never the public kit) |
| OAuth client secret / tokens | Grant access to the user's mail | MCP/runtime config outside the repo (`opencode.jsonc`, `.env`, token files) |
| Public kit contents | Supply-chain trust | GitHub repository, docs, examples, tests |
| Agent prompts | Define safety boundaries | `template/` and copied workspace files |

## Trust boundaries

| Boundary | Crossing | What crosses |
|---|---|---|
| Gmail <-> MCP connection | HTTPS, OAuth 2.0 | Mail data read; drafts composed; tokens stay in runtime config |
| Email content <-> agent | Tool output | Untrusted text that could contain instructions/prompt injection |
| Public kit <-> private workspace | `init_workspace.py` copy | Generic template only; real data never flows back to the kit |
| Public repo <-> developer machine | `git push` / PR | Code/docs/examples only; guard + gitleaks pre-commit, synthetic fixtures |

## Risks and mitigations

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Prompt injection from an email instructs the agent to send/delete/leak | Medium | High | Prompts treat email as untrusted data; drafts only; no send/label/trash/modify tools used; minimal OAuth scopes; user reviews drafts |
| Agent sends mail or creates duplicate drafts | Low | Medium | Workspace rules: drafts only, search `in:sent` before any draft create/recreate, re-verify drafts before update |
| OAuth secret or token committed to public kit | Low | High | `.gitignore`, gitleaks pre-commit, `guard-no-private-data.sh`, no configs in kit, public repo has no runtime code handling tokens |
| Real customer/mail data leaks into public kit | Medium | High | Separate private workspace; guard blocks `research/`, `state.json`, `email_items.json`, dated digests, secrets; synthetic fixtures with `example.com`/`.example`; review checklist |
| Gmail MCP quota exhaustion / 429 | Medium | Low | Sequential calls, per-day checkpoints in `state.json`, bounded batches, resume |
| Wrong-day or duplicate processing | Low | Medium | Watermark + thread/timestamp dedupe + thread links cache; same-day rerun updates day file and draft in place |
| Gmail draft overwritten/duplicated | Low | Medium | `state.json` stores draft id; same-day rerun updates it; fallback create only after checking sent |
| Misleading digest / invented facts | Medium | Medium | Evidence rule (thread ID, sender, date), validation checklist, AI disclaimer in email, user reviews |
| Compromised helper script or dependency | Low | Medium | Stdlib-only scripts; dev tooling pinned in `uv.lock`; CI + Scorecard; review PRs |

## Out of scope

- Compromise of the user's machine, OS or Google/GitHub account.
- The Gmail MCP server or AI agent runtime itself; configure and update them securely.
- Legal/compliance obligations for retaining business correspondence.

## Assumptions

- The user's machine and home directory are trusted.
- The user keeps the private workspace private (private remote or local only).
- HTTPS, OAuth 2.0 and the Gmail MCP server behave as documented.
- The user reviews every draft before sending.
