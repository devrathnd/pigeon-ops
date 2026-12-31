#!/usr/bin/env python3
"""Stamp a private PigeonOps workspace from template/.

Usage:
  python3 scripts/init_workspace.py ../my-workspace \
      --name "Acme Traders" --mailbox info@acme.example \
      --draft-from owner@acme.example --to info@acme.example \
      --timezone Asia/Kolkata --tz-label IST --currency "₹"

The target directory must be new or empty. Copies template/, fills placeholders
in every copied file, and copies the two helper scripts into <target>/scripts/.
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from collections.abc import Sequence
from pathlib import Path

KIT_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = KIT_ROOT / "template"
HELPERS = ("digest_marks.py", "research_todos.py")
PLACEHOLDER_RE = re.compile(r"__[A-Z][A-Z0-9_]*__")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("target", type=Path, help="directory for the new private workspace")
    parser.add_argument("--name", required=True, help="workspace / business display name")
    parser.add_argument("--mailbox", required=True, help="mailbox to scan (e.g. info@acme.example)")
    parser.add_argument(
        "--draft-from", dest="draft_from", default=None, help="mailbox that holds the draft"
    )
    parser.add_argument("--to", dest="digest_to", default=None, help="daily email recipient")
    parser.add_argument("--timezone", default="UTC", help="IANA timezone, e.g. Asia/Kolkata")
    parser.add_argument(
        "--tz-label", dest="tz_label", default="UTC", help="short timezone label, e.g. IST"
    )
    parser.add_argument("--currency", default="$", help="currency symbol or prefix, e.g. '₹'")
    parser.add_argument(
        "--subject-prefix",
        dest="subject_prefix",
        default=None,
        help="email subject prefix inside brackets (default: '<name> daily')",
    )
    return parser


def replacements(args: argparse.Namespace) -> dict[str, str]:
    return {
        "__WORKSPACE_NAME__": args.name,
        "__SUBJECT_PREFIX__": args.subject_prefix or f"{args.name} daily",
        "__MAILBOX__": args.mailbox,
        "__DRAFT_FROM__": args.draft_from or args.mailbox,
        "__DIGEST_TO__": args.digest_to or args.mailbox,
        "__TIMEZONE__": args.timezone,
        "__TZ_LABEL__": args.tz_label,
        "__CURRENCY__": args.currency,
    }


def fill_placeholders(root: Path, values: dict[str, str]) -> list[str]:
    """Replace placeholders in every text file; return any leftovers found."""
    leftovers: list[str] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        new = text
        for key, value in values.items():
            new = new.replace(key, value)
        if new != text:
            path.write_text(new, encoding="utf-8")
        found = sorted(set(PLACEHOLDER_RE.findall(new)))
        if found:
            leftovers.extend(f"{path.relative_to(root)}: {', '.join(found)}")
    return leftovers


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    target: Path = args.target
    if target.exists() and any(target.iterdir()):
        print(f"error: target is not empty: {target}", file=sys.stderr)
        return 1
    if not TEMPLATE.is_dir():
        print(f"error: template directory not found: {TEMPLATE}", file=sys.stderr)
        return 1

    target.mkdir(parents=True, exist_ok=True)
    shutil.copytree(TEMPLATE, target, dirs_exist_ok=True)

    scripts_dir = target / "scripts"
    scripts_dir.mkdir(parents=True, exist_ok=True)
    for name in HELPERS:
        shutil.copy2(KIT_ROOT / "scripts" / name, scripts_dir / name)

    values = replacements(args)
    leftovers = fill_placeholders(target, values)
    if leftovers:
        print("error: unfilled placeholders in template:", file=sys.stderr)
        for item in leftovers:
            print(f"  {item}", file=sys.stderr)
        return 1

    print(f"Workspace created: {target}")
    print(f"  scan mailbox : {values['__MAILBOX__']}")
    print(f"  draft mailbox: {values['__DRAFT_FROM__']} -> {values['__DIGEST_TO__']}")
    print(f"  timezone     : {values['__TIMEZONE__']} ({values['__TZ_LABEL__']})")
    print("Next steps:")
    print("  1. Edit research/products.md and research/customer-registry.csv for your business.")
    print("  2. Connect your Gmail MCP (read for the scan mailbox, compose for the draft mailbox).")
    print("  3. cp research/daily/state.example.json research/daily/state.json")
    print("     and set covers_until to your seed start (e.g. 2026-01-01T00:00:00+00:00).")
    print('  4. Ask your agent: "run the digest now".')
    print("  5. Keep this workspace private: git init, private remote, never push to the kit.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
