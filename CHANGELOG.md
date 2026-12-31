# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this
project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Workspace template: generic daily digest prompt, email format (five sections + change
  pills + roll-off), research sub-agent prompts, research file starters, state and
  snapshot examples.
- Helpers: `init_workspace.py` (placeholder-filling workspace stamper with `--help`),
  `digest_marks.py` (NEW/UPDATED snapshot diff), `research_todos.py` (idempotent todo
  collector).
- Docs: tutorial, how-to guides (Gmail MCP, automation, customisation, privacy, keeping
  the kit updated), reference, architecture, threat model, prior art and ADR.
- Synthetic examples (digest, email draft screenshot, research brief) and pytest suite;
  pre-commit guard + gitleaks; CI and Scorecard workflows.
- Project scaffold from the `oss-python` template, reshaped for a prompt/workspace kit
  (dev tooling only, no published package).
- Ported latest generic prompt/helper updates: on-demand `viewUrl` fetch + link-cache
  pruning, stable row ids for `UPDATED` pills, loud failure for missing snapshot dates,
  source-id todo status preservation + atomic writes, and guard support for filename
  arguments (run in CI with gitleaks).

### Fixed

- Guard script now works with macOS bash 3.2 (no `mapfile`); guard test skips on Windows.
- Scorecard workflow pinned to an existing scorecard-action release (`v2.6.0`).

[Unreleased]: https://github.com/devrathnd/pigeon-ops/compare/HEAD
