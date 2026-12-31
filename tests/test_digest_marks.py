from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / "scripts" / "digest_marks.py"
FIXTURE = REPO_ROOT / "tests" / "fixtures" / "email_items.json"


def run_marks(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def test_marks_new_and_updated(tmp_path: Path) -> None:
    snap = tmp_path / "research" / "daily" / "email_items.json"
    snap.parent.mkdir(parents=True)
    shutil.copy2(FIXTURE, snap)

    result = run_marks(tmp_path)
    assert result.returncode == 0, result.stderr
    out = result.stdout
    assert "NEW     act:new | New Co" in out
    assert "UPDATED act:a | Contoso Tools | fields: action, deadline" in out
    assert "UPDATED wait:a | Fabrikam Steel | fields: next_follow_up" in out
    assert "NEW     money:new | Contoso Tools" in out
    assert "UPDATED money:a" not in out  # only a (§N) suffix / priority changed
    assert "UPDATED act:b" not in out  # priority-only change is ignored
    assert "REMOVED act:gone | Old Co" in out
    assert "Totals: 2 NEW, 2 UPDATED" in out


def test_marks_explicit_dates(tmp_path: Path) -> None:
    snap = tmp_path / "research" / "daily" / "email_items.json"
    snap.parent.mkdir(parents=True)
    shutil.copy2(FIXTURE, snap)

    result = run_marks(tmp_path, "2026-01-14", "2026-01-15")
    assert result.returncode == 0, result.stderr
    assert "Snapshot diff: 2026-01-14 -> 2026-01-15" in result.stdout


def test_marks_missing_snapshot(tmp_path: Path) -> None:
    result = run_marks(tmp_path)
    assert result.returncode == 1
    assert "snapshot file not found" in result.stderr


def test_marks_missing_date_fails_loudly(tmp_path: Path) -> None:
    snap = tmp_path / "research" / "daily" / "email_items.json"
    snap.parent.mkdir(parents=True)
    shutil.copy2(FIXTURE, snap)

    result = run_marks(tmp_path, "2026-01-12", "2026-01-13")
    assert result.returncode == 1
    assert "no snapshot for 2026-01-12, 2026-01-13" in result.stderr
    assert "no earlier snapshot" in result.stderr

    result = run_marks(tmp_path, "2026-01-14", "2026-01-20")
    assert result.returncode == 1
    assert "latest earlier snapshot: 2026-01-15" in result.stderr
