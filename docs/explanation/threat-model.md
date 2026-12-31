# Threat model

A short, living document. Review it before each release; update it when data flows,
storage locations or network calls change.

## Assets

| Asset | Why it matters | Where it lives |
|---|---|---|
| Personal/user data | Private; disclosure can be irreversible | Instance directory on the user's machine |
| OAuth tokens / API keys | Grant access to the user's accounts | Instance directory, file permissions `0600` |
| Source code and releases | Supply-chain trust | Git repository, PyPI, GitHub Releases |
| CI credentials | Could tamper with releases | GitHub Actions secrets / OIDC only, never static tokens |

## Trust boundaries

| Boundary | Crossing | What crosses |
|---|---|---|
| Repository <-> instance directory | The user's filesystem | Nothing; the repo never contains instance data |
| Local tool <-> external API | HTTPS, OAuth 2.0 | Tokens and API payloads only |
| Browser <-> local tool (OAuth) | Loopback redirect (`127.0.0.1`) | Authorization code |
| Local repository <-> GitHub | `git push` / pull requests | Code and docs only, reviewed by a human |
| CI <-> PyPI | OIDC Trusted Publishing | Short-lived publish token, no stored secrets |

## Risks and mitigations

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Personal data leaks into the repository | Medium | High | Instance directory outside the repo; `.gitignore`; pre-commit hook `guard-no-private-data`; gitleaks; synthetic fixtures only; review checklist |
| Token theft from disk | Low | High | `0600` permissions, `0700` directory, never logged, never committed; optional OS keychain backend |
| Secrets or personal values printed in logs/errors | Medium | Medium | Log counts and dates only; never echo payloads; tests for error messages |
| Malicious or unexpected input files | Medium | Medium | Validate paths (no traversal), size limits, treat documents as untrusted |
| Compromised dependency | Low | High | Few dependencies; `uv.lock` committed; Dependabot alerts; review new deps |
| Compromised release pipeline | Low | High | Least-privilege workflow permissions; Trusted Publishing; protected `main`; Scorecard |
| Unencrypted backups | Medium | High | Document encrypted backups (e.g. restic/borg) in the README/how-to; never commit backups |

## Out of scope

- Compromise of the user's operating system or Google/GitHub account.
- Physical access to an unlocked machine.

## Assumptions

- The user's machine and home directory are trusted.
- HTTPS and the external API's authentication are sound.
