#!/usr/bin/env python3
"""Compute NEW / UPDATED marks between two days in research/daily/email_items.json.

Usage:
  python3 scripts/digest_marks.py                 # compare the two latest dates
  python3 scripts/digest_marks.py 2026-01-14 2026-01-15
  python3 scripts/digest_marks.py --root ../my-workspace

Rules (see template/research/daily/PROMPT.md -> "Change pills"):
- NEW: id absent from the previous day's snapshot.
- UPDATED: same id present, but a counted field changed.
  - actions: 'action', 'deadline'   (priority and Nd age are NOT compared)
  - waiting: 'waiting_for', 'next_follow_up'   (Nd age is NOT compared)
  - money:   'group', 'amount', 'reference', 'next_action' (ignore '(§N)' suffix)
- Removed rows are reported but never tagged in the email.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any

FIELDS: dict[str, list[str]] = {
    "actions": ["action", "deadline"],
    "waiting": ["waiting_for", "next_follow_up"],
    "money": ["group", "amount", "reference", "next_action"],
}


def norm(value: object) -> str:
    text = "" if value is None else str(value)
    text = re.sub(r"\s*\(§\d+\)\s*$", "", text)
    return re.sub(r"\s+", " ", text).strip()


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("prev", nargs="?", help="previous date (YYYY-MM-DD)")
    parser.add_argument("cur", nargs="?", help="current date (YYYY-MM-DD)")
    parser.add_argument(
        "--root",
        type=Path,
        default=None,
        help="workspace root (default: parent of the scripts/ directory)",
    )
    args = parser.parse_args(argv)
    if bool(args.prev) != bool(args.cur):
        parser.error("give both prev and cur dates, or neither")

    root = args.root if args.root is not None else Path(__file__).resolve().parent.parent
    snap = root / "research" / "daily" / "email_items.json"
    if not snap.is_file():
        print(f"error: snapshot file not found: {snap}", file=sys.stderr)
        return 1
    data: dict[str, Any] = json.loads(snap.read_text(encoding="utf-8"))
    days: dict[str, Any] = data.get("days", {})
    if args.prev and args.cur:
        prev_date, cur_date = args.prev, args.cur
        missing = [d for d in (prev_date, cur_date) if d not in days]
        if missing:
            earlier = [d for d in sorted(days) if d < cur_date]
            hint = f"latest earlier snapshot: {earlier[-1]}" if earlier else "no earlier snapshot"
            print(
                f"error: no snapshot for {', '.join(missing)} ({hint})",
                file=sys.stderr,
            )
            return 1
    else:
        dates = sorted(days)
        if len(dates) < 2:
            print("error: need at least two snapshot dates in email_items.json", file=sys.stderr)
            return 1
        prev_date, cur_date = dates[-2], dates[-1]

    prev = days[prev_date]
    cur = days[cur_date]
    print(f"Snapshot diff: {prev_date} -> {cur_date}")
    summary: list[tuple[str, str, str, str]] = []
    for kind, fields in FIELDS.items():
        prev_rows = {x["id"]: x for x in prev.get(kind, [])}
        cur_rows = {x["id"]: x for x in cur.get(kind, [])}
        print(f"\n== {kind} ==")
        for rid, row in cur_rows.items():
            customer = str(row.get("customer", ""))
            if rid not in prev_rows:
                print(f"NEW     {rid} | {customer}")
                summary.append(("NEW", kind, rid, customer))
                continue
            old = prev_rows[rid]
            changed = [f for f in fields if norm(old.get(f)) != norm(row.get(f))]
            if changed:
                print(f"UPDATED {rid} | {customer} | fields: {', '.join(changed)}")
                summary.append(("UPDATED", kind, rid, customer))
        for rid, row in prev_rows.items():
            if rid not in cur_rows:
                print(f"REMOVED {rid} | {row.get('customer', '')}")
    print("\nSummary:")
    for mark, kind, rid, customer in summary:
        print(f"{mark:7} {kind:8} {customer} ({rid})")
    new_count = sum(1 for s in summary if s[0] == "NEW")
    updated_count = sum(1 for s in summary if s[0] == "UPDATED")
    print(f"Totals: {new_count} NEW, {updated_count} UPDATED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
