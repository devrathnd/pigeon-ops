# pigeon-ops

[![CI](https://github.com/devrathnd/pigeon-ops/actions/workflows/ci.yml/badge.svg)](https://github.com/devrathnd/pigeon-ops/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/pigeon-ops)](https://pypi.org/project/pigeon-ops/)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)
[![OpenSSF Scorecard](https://api.securityscorecards.dev/projects/github.com/devrathnd/pigeon-ops/badge)](https://securityscorecards.dev/viewer/?uri=github.com/devrathnd/pigeon-ops)

Agent-run inbox operations workspace: daily brief, commitments ledger, and growth research in plain Markdown

## Why

_Replace with three to five bullets: the problem, who it is for, what makes it different.
Keep it under 150 words._

## Features

- _One bullet per user-visible capability. Replace the sample commands below with real ones._

## Quickstart

Requires Python 3.11+ and [uv](https://docs.astral.sh/uv/). `setup.sh` installs uv for you
if it is missing.

```bash
git clone https://github.com/devrathnd/pigeon-ops.git
cd pigeon-ops
./setup.sh                 # creates .venv, installs dependencies and git hooks (idempotent)
uv run pigeon-ops --help
uv run pigeon-ops hello
```

Once the project is on PyPI, users can skip all of that:

```bash
uvx pigeon-ops --help    # or: pipx install pigeon-ops
```

## Documentation

- [Tutorial](docs/tutorial.md): from zero to a first result in ten minutes
- [How-to guides](docs/how-to/): maintaining the project, cutting a release
- [Reference](docs/reference/cli.md): every command and option
- [Architecture](docs/explanation/architecture.md), [roadmap](docs/explanation/roadmap.md),
  [threat model](docs/explanation/threat-model.md) and [decisions](docs/adr/)

## Privacy

_Keep this section if the project touches personal data; otherwise delete it. State plainly
what is stored, where, and what leaves the machine (ideally: nothing)._

- Everything stays on your machine. No accounts, no telemetry, no network calls except
  the ones you configure.
- Nothing personal ever belongs in this repository. The pre-commit hook
  `guard-no-private-data` refuses anything under `data/` or `secrets/`, databases
  (`*.db`) and credential files.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development setup, branch and commit
conventions, and the policy on AI-assisted contributions. For security issues, read
[SECURITY.md](SECURITY.md) and use private vulnerability reporting instead of a public issue.

## License

[Apache-2.0](LICENSE) © 2026 Devrath N D
