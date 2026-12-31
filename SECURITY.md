# Security policy

## Supported versions

| Version | Supported |
|---|---|
| `main` | :white_check_mark: |
| latest release | :white_check_mark: |
| older releases | :x: |

Fixes land on `main` and in the next release. There is no backporting policy for older
releases.

## Reporting a vulnerability

Please use GitHub **private vulnerability reporting**: the "Security" tab of the
repository, then "Report a vulnerability". If that is unavailable, see the contact
options in `security-insights.yml`.

Please do not open a public issue for a security problem.

We aim to acknowledge a report within 5 working days and to fix or mitigate it within
90 days. Coordinated disclosure is preferred: we will credit you in the release notes
unless you prefer otherwise. There is no bug bounty.

## Scope

In scope:

- Leakage of personal data or credentials through the repository, logs, generated
  reports or error messages
- Token or credential handling (storage, permissions, refresh, revocation)
- Path handling when the project reads or writes files outside its own data directory
- Dependencies with known vulnerabilities that affect this project

Out of scope:

- Compromise of the user's own machine, operating system or Google/GitHub account
- Issues that require an attacker to already have write access to the repository
- Vulnerabilities in a third-party service that cannot be triggered through this project

When in doubt, report it privately. We would rather read a false positive than miss a
real problem.
