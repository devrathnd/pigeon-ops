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
7. **PyPI Trusted Publishing**: on PyPI, add a trusted publisher for the project with
   owner `devrathnd`, repository `pigeon-ops`, workflow `release.yml`,
   environment `pypi`; then create the `pypi` environment in the GitHub repository
   settings. No API tokens are stored anywhere.
8. **Name check**: confirm the distribution name `pigeon-ops` is still free on PyPI
   before the first release. If it is taken, change `[project].name` in `pyproject.toml`
   and the `pigeon-ops`-based references in README/CONTRIBUTING.

## 2. Review policy

- Every change arrives through a pull request and needs a green CI run.
- Keep pull requests small and focused; one logical change each.
- Check that no personal data, real exports or credentials sneak in (the pre-commit guard
  catches the obvious cases, not all of them).
- For AI-assisted pull requests, the template asks for the tool, model and what it did.
  The author must be able to explain every line; reject otherwise.

## 3. Dependencies

- Dependabot opens weekly pull requests for Python packages and GitHub Actions.
- Merge security updates promptly; group routine dev-dependency bumps.
- New runtime dependencies need a justification in the pull request; prefer the standard
  library.
- `uv.lock` is committed and is the single source of reproducible installs. Never edit it
  by hand; run `uv lock` / `just install`.

## 4. Conventions

- Branches: `<type>/<short-description>`; never commit directly to `main`.
- Commits: Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:` ...).
- Changelog: add an entry under `[Unreleased]` in `CHANGELOG.md` for every user-visible
  change, using [Keep a Changelog](https://keepachangelog.com) categories.
- Decisions: add an ADR in `docs/adr/` (copy `template.md`) for anything that changes the
  architecture, data format or a public interface.
- Security posture: keep `security-insights.yml` current (owners, tools, contact).

## 5. Auditing a repository against the standard files

If you have the dotfiles scaffold installed, run:

```bash
new-project audit .
```

It lists any missing standard files (LICENSE, SECURITY.md, issue forms, workflows, ...).
