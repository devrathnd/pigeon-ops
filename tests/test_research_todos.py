from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / "scripts" / "research_todos.py"
FIXTURE = REPO_ROOT / "tests" / "fixtures" / "workspace"


def run_todos(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root)],
        capture_output=True,
        text=True,
        check=False,
    )


def test_collects_todos_and_preserves_status(tmp_path: Path) -> None:
    ws = tmp_path / "ws"
    shutil.copytree(FIXTURE, ws)

    first = run_todos(ws)
    assert first.returncode == 0, first.stderr
    out = (ws / "research" / "daily" / "research-todos.md").read_text(encoding="utf-8")
    assert (
        "| done | Call two example distributors to confirm lead times and ask whether they "
        "buy fasteners locally; log findings in `prospects.md`. | "
        "research-brief-2026-01-15.md#item-1 | 2026-01-15 |"
    ) in out
    assert "| open | Email the association for the member list. |" in out
    assert "research-brief-2026-01-15.md#item-2" in out
    assert "item-3" not in out
    assert "2 todos (1 open)" in first.stdout

    # Idempotent: re-running keeps the same rows and statuses.
    second = run_todos(ws)
    assert second.returncode == 0, second.stderr
    assert (ws / "research" / "daily" / "research-todos.md").read_text(encoding="utf-8") == out
    assert "2 todos (1 open)" in second.stdout

    # Status is keyed by source item, so a wording edit keeps done/dropped status.
    brief = ws / "research" / "daily" / "research-brief-2026-01-15.md"
    brief.write_text(
        brief.read_text(encoding="utf-8").replace(
            "Call two example distributors to confirm lead times and ask whether they buy "
            "fasteners locally; log findings in `prospects.md`.",
            "Call two example distributors and log lead times in `prospects.md`.",
        ),
        encoding="utf-8",
    )
    third = run_todos(ws)
    assert third.returncode == 0, third.stderr
    out3 = (ws / "research" / "daily" / "research-todos.md").read_text(encoding="utf-8")
    assert (
        "| done | Call two example distributors and log lead times in `prospects.md`. | "
        "research-brief-2026-01-15.md#item-1 | 2026-01-15 |"
    ) in out3
    assert not (ws / "research" / "daily" / "research-todos.md.tmp").exists()


def test_missing_daily_dir_errors(tmp_path: Path) -> None:
    result = run_todos(tmp_path)
    assert result.returncode == 1
    assert "research/daily not found" in result.stderr
