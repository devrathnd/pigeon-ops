# How to maintain this repository

Everything a maintainer needs after the first push to GitHub.

## 1. One-time GitHub setup

Do these once, right after the repository is created and pushed:

1. **Account security**: enable two-factor authentication (required by the OpenSSF OSPS
   Baseline).
2. **Branch protection** on `main`: require pull requests, require the `test` status check
   from CI, disallow force pushes and deletions.
3. **Secret scanning** and **push protection**: Settings → Code security.
4. **Private vulnerability reporting**: Settings → Code security → enable it (SECURITY.md
   points reporters there).
5. **Dependabot alerts** and automated security updates: Settings → Code security.
6. **Discussions**: enable them (CONTRIBUTING.md points questions there).
7. **No package publishing**: this repo is a prompt/workspace kit, not published to PyPI or
   npm. `pyproject.toml` is dev tooling only; there is no release workflow to configure.

## 2. Review policy

- Every change arrives through a pull request and needs a green CI run.
- Keep pull requests small and focused; one logical change each.
- Check that no personal data, real emails/customers, thread IDs, exports or credentials
  sneak in (the pre-commit guard catches the obvious path cases; review the diff — it does
  not catch real names inside prompt examples).
- Template/prompt changes: verify placeholders are declared in `scripts/init_workspace.py`
  and rendered correctly (`python3 scripts/init_workspace.py /tmp/ws ...`).
- For AI-assisted pull requests, the template asks for the tool, model and what it did.
  The author must be able to explain every line; reject otherwise.

## 3. Dependencies

- Runtime helpers copied into workspaces (`digest_marks.py`, `research_todos.py`,
  `init_workspace.py`) must stay **stdlib-only** on Python 3.11+.
- Dev dependencies (pytest, ruff, mypy, pre-commit) live in `[dependency-groups].dev`;
  `uv.lock` is committed. Dependabot opens weekly PRs.
- Justify any new dev dependency in the PR.

## 4. Conventions

- Branches: `<type>/<short-description>`; never commit directly to `main`.
- Commits: Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:` ...).
- Changelog: add an entry under `[Unreleased]` in `CHANGELOG.md` for every user-visible
  change, using [Keep a Changelog](https://keepachangelog.com) categories.
- Decisions: add an ADR in `docs/adr/` (copy `template.md`) for anything that changes the
  workspace structure, file formats or public behaviour.
- Security posture: keep `security-insights.yml` current (owners, links, contact).

## 5. Keeping the template and workspaces in sync

- `template/` is the canonical generic source. Port generic changes there; never copy real
  workspace data. See [update-the-kit](update-the-kit.md).
- Run the sanitization pass before pushing prompt/template changes:
  - search tracked files for your private identifiers (company, people, domains,
    addresses, thread IDs);
  - confirm `tests/test_init_workspace.py` passes and all placeholders are filled;
  - `uv run pre-commit run --all-files` (guard + gitleaks).

## 6. Auditing a repository against the scaffold standard

If you have the dotfiles scaffold installed, run:

```bash
new-project audit .
```

It lists any missing standard files (LICENSE, SECURITY.md, issue forms, workflows, ...).
This repo intentionally removes `src/` and the release workflow because it ships a
template + scripts rather than a published package.
