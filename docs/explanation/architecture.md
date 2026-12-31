# Architecture

_Explain how the project is put together: the main components, how data flows between
them, and the constraints that shape the design. Keep it short and update it when the
structure changes. Below is the starting point from the scaffold._

## Shape of the code

```text
src/pigeon_ops/
  __init__.py   package metadata (__version__ from installed package metadata)
  cli.py        argparse entry point: build_parser() -> run() -> main()
  __main__.py   python -m pigeon_ops
tests/          pytest suite, synthetic fixtures only, no network
docs/           Diátaxis docs + ADRs
scripts/        developer scripts (pre-commit private-data guard)
```

## Design rules

- **CLI first.** `main(argv) -> int` returns an exit code, so the whole tool is testable
  without spawning processes. Output goes to a stream passed in, which makes the JSON and
  quiet modes easy to test.
- **Small, pure functions** for the logic; I/O at the edges. Anything touching the
  network, the clock, the filesystem or credentials is a thin wrapper around a pure core.
- **Data stays outside the repository.** The instance directory (configuration, tokens,
  downloads, databases, documents) lives in a user directory; the repository contains
  only code. See [threat-model.md](threat-model.md).
- **Configuration is data.** Prefer explicit config files over hidden environment
  state; allow one environment variable to relocate the whole instance directory.

## Decisions

Every structural choice worth remembering is recorded as an ADR in [../adr/](../adr/):
- [0001 — use uv and the src layout](../adr/0001-use-uv-and-src-layout.md)
