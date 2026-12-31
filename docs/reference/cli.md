# CLI reference

`pigeon-ops` follows the project's command-line conventions: every command has
`--help`; `--json` is available wherever the output is data; global flags are accepted
before or after the command (`pigeon-ops --json hello` and `pigeon-ops hello --json`
are equivalent).

## Global options

| Option | Meaning |
|---|---|
| `--version` | Print the version and exit |
| `--json` | Emit machine-readable JSON where supported |
| `--no-color` | Disable coloured output |
| `-v`, `--verbose` | More detail; repeat for even more |
| `-q`, `--quiet` | Errors only |
| `-h`, `--help` | Show help and exit |

## Exit codes

| Code | Meaning |
|---|---|
| `0` | Success |
| `1` | Runtime error (message on stderr) |
| `2` | Usage error (bad arguments; argparse prints the usage line) |

## Commands

### `hello [NAME]`

Smoke-test command. Prints `Hello, <NAME>!` (`world` by default).

```bash
pigeon-ops hello
pigeon-ops hello Ada --json     # {"message": "Hello, Ada!"}
```

_Replace this section as real commands are added; keep one subsection per command._
