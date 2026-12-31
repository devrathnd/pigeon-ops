# Keep private data out of the public kit

The kit repository is public. Your workspace is private. This page explains the boundary
and the guards.

## The rule

- **Public kit (`pigeon-ops`)**: prompts, template skeleton, helper scripts, docs and
  synthetic examples only. Fictional organisations, `example.com` / `.example` addresses,
  invented thread IDs and amounts.
- **Private workspace (created by `init_workspace.py`)**: real mail-derived data —
  digests, `state.json`, `email_items.json`, lessons, registry, research files, thread IDs,
  customer names. Keep it in its own private repo or local directory.

Never copy real workspace files into the kit, even in a branch or PR. If you must
backfill test data, write a synthetic fixture under `tests/fixtures/` or `examples/`.

## Guards in the kit

1. **`.gitignore`** ignores secrets and local config (`opencode.jsonc`, `.env`, token
   files, `.obsidian/`, `data/`, `*.db`).
2. **Pre-commit hook `guard-no-private-data`** (`scripts/guard-no-private-data.sh`) refuses
   staged paths matching secrets, `opencode.jsonc`, `research/` at the repo root,
   `consulting/`, generated `state.json` / `email_items.json` inside `template/`, dated
   digests, `research-brief-*` files, `data/`, `.obsidian/` and credential files. Synthetic
   fixtures under `tests/fixtures/`, `docs/examples/` and `examples/` are allowed.
3. **gitleaks** runs in pre-commit and recent versions catch committed secrets.
4. **CI** runs the private-data guard over every tracked file and runs gitleaks, so a
   bypassed or missing local hook still fails the pull request.
5. **MCP/OAuth configs** live outside the repo or are gitignored; never paste client
   secrets into prompts, issues or docs.

Run the checks locally before committing:

```bash
uv run pre-commit run --all-files
```

## Workspace privacy

- Create the workspace with a private remote (or no remote).
- `template/.gitignore` already excludes `opencode.jsonc`, `.env`, token files and
  `.obsidian/`.
- The daily email draft is created by your agent in Gmail; attachments/catalogues should
  be added by hand before sending.
- The public kit should never receive real email addresses, thread URLs, PO numbers or
  customer names. If you find any in the kit, report it privately (see
  [SECURITY.md](../../SECURITY.md)).

## If something leaks

Do not just delete it in a follow-up commit. Tell the maintainers privately
([SECURITY.md](../../SECURITY.md)) so history can be rewritten and any exposed credential
rotated.
