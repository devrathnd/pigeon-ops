# Roadmap

_Keep this public and honest: what is next, what is explicitly not planned, and what would
need help. Move items out when they ship; add new ones at the bottom._

## Now

- [ ] Gather feedback from the first real workspaces (prompt clarity, roll-off tuning,
      email format).
- [ ] Add a small example workspace walkthrough video/gif or asciinema to the README if
      useful.

## Next

- [ ] Optional `scripts/sync_workspace.py` (or documented diff command) to update an
      existing private workspace from `template/` without touching data files.
- [ ] More helper tests around edge cases (empty snapshots, malformed briefs, timezone
      boundaries).

## Later

- [ ] Optional Phase 2 mechanical helper (search/dedupe/skeleton) for runtimes that can run
      code actions unattended, keeping prompts as the spec.
- [ ] Additional language/localisation examples for the email format.

## Not planned

- A hosted service, SaaS dashboard or telemetry.
- A Gmail MCP server or sending/auto-reply/label automation — drafts only, human sends.
- Auto-editing research conclusions from a digest run — suggestions only.
- Bulk newsletter digests, RSS/news pipelines or inbox-zero cleanup.
