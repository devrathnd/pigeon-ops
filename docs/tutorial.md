# Tutorial: from zero to a first result

This tutorial takes about ten minutes and assumes no prior knowledge of the code base.

## 1. Install the development environment

```bash
git clone https://github.com/devrathnd/pigeon-ops.git
cd pigeon-ops
./setup.sh
```

`setup.sh` installs [uv](https://docs.astral.sh/uv/) if it is missing, creates `.venv`,
installs the package with its dev dependencies, and installs the git hooks. It is
idempotent: run it again whenever something feels off.

## 2. Run the command-line tool

```bash
uv run pigeon-ops --help
uv run pigeon-ops hello
uv run pigeon-ops hello --json
```

`uv run` executes the tool inside the project environment, so you never have to activate
a virtual environment.

## 3. Make a change and see it tested

1. Open `src/pigeon_ops/cli.py` and change the greeting text.
2. Run the tests: `uv run pytest`. One test now fails and shows you exactly where the
   behaviour is asserted.
3. Update the test in `tests/test_cli.py`, run `uv run pytest` again, then run the
   read-only checks from `AGENTS.md`.
4. Commit on a branch, not on `main`:
   `git switch -c feat/nicer-greeting && git commit -am "feat: nicer greeting"`.

## 4. Where to go next

- Change how the project is maintained or released: [how-to guides](how-to/)
- Look up commands and options: [reference](reference/cli.md)
- Understand the design and the rules: [architecture](explanation/architecture.md),
  [threat model](explanation/threat-model.md), [decisions](adr/)
