"""Command-line entry point for demo-tool.

CLI conventions for this project (keep them in new commands):
- every command has --help; --version is global
- --json wherever the output is data
- --quiet / --verbose, --no-color
- exit codes: 0 ok, 1 runtime error, 2 usage error
- global flags are accepted before or after the command (`tool --json cmd` and `tool cmd --json`)
- never print secrets or personal data
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from typing import TextIO

from demo_tool import __version__

EXIT_OK = 0
EXIT_ERROR = 1
EXIT_USAGE = 2


def _common_flags() -> argparse.ArgumentParser:
    """Flags shared by the main parser and every subcommand.

    Defaults are suppressed here so that a subcommand parser never overwrites a value
    the user passed before the subcommand (argparse would otherwise reset it).
    """
    parent = argparse.ArgumentParser(add_help=False)
    parent.add_argument(
        "--json",
        action="store_true",
        default=argparse.SUPPRESS,
        help="emit machine-readable JSON where supported",
    )
    parent.add_argument(
        "--no-color",
        action="store_true",
        default=argparse.SUPPRESS,
        help="disable coloured output",
    )
    parent.add_argument(
        "-v", "--verbose", action="count", default=argparse.SUPPRESS, help="more detail"
    )
    parent.add_argument(
        "-q", "--quiet", action="store_true", default=argparse.SUPPRESS, help="only errors"
    )
    return parent


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="demo-tool",
        description='Demo tool "quoted" & <weird> | chars',
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument(
        "--json", action="store_true", help="emit machine-readable JSON where supported"
    )
    parser.add_argument("--no-color", action="store_true", help="disable coloured output")
    parser.add_argument("-v", "--verbose", action="count", default=0, help="more detail")
    parser.add_argument("-q", "--quiet", action="store_true", help="only errors")

    common = _common_flags()
    sub = parser.add_subparsers(dest="command", required=True, metavar="COMMAND")

    hello = sub.add_parser("hello", parents=[common], help="smoke-test command")
    hello.add_argument("name", nargs="?", default="world", help="who to greet")
    return parser


def run(args: argparse.Namespace, stdout: TextIO) -> int:
    """Execute the parsed command; returns the process exit code."""
    match args.command:
        case "hello":
            payload = {"message": f"Hello, {args.name}!"}
            if args.json:
                print(json.dumps(payload), file=stdout)
            elif not args.quiet:
                print(payload["message"], file=stdout)
            return EXIT_OK
        case _:  # pragma: no cover - argparse rejects unknown commands first
            print(f"unknown command: {args.command}", file=sys.stderr)
            return EXIT_USAGE


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point used by the console script."""
    args = build_parser().parse_args(argv)
    return run(args, sys.stdout)


if __name__ == "__main__":
    sys.exit(main())
