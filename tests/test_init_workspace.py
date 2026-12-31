from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / "scripts" / "init_workspace.py"
PLACEHOLDER_RE = re.compile(r"__[A-Z][A-Z0-9_]*__")


def run_init(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def test_init_fills_placeholders_and_copies_helpers(tmp_path: Path) -> None:
    target = tmp_path / "ws"
    result = run_init(
        str(target),
        "--name",
        "Acme Traders",
        "--mailbox",
        "info@acme.example",
        "--draft-from",
        "owner@acme.example",
        "--to",
        "digest@acme.example",
        "--timezone",
        "Asia/Kolkata",
        "--tz-label",
        "IST",
        "--currency",
        "₹",
    )
    assert result.returncode == 0, result.stderr
    assert "Workspace created" in result.stdout

    prompt = (target / "research" / "daily" / "PROMPT.md").read_text(encoding="utf-8")
    assert "info@acme.example" in prompt
    assert "owner@acme.example" in prompt
    assert "digest@acme.example" in prompt
    assert "[Acme Traders daily]" in prompt
    assert "Asia/Kolkata" in prompt
    assert "₹" in prompt
    assert (target / "scripts" / "digest_marks.py").is_file()
    assert (target / "scripts" / "research_todos.py").is_file()
    assert (target / ".gitignore").is_file()
    for path in target.rglob("*"):
        if path.is_file():
            assert not PLACEHOLDER_RE.search(path.read_text(encoding="utf-8")), path


def test_init_refuses_non_empty_target(tmp_path: Path) -> None:
    target = tmp_path / "ws"
    target.mkdir()
    (target / "keep.txt").write_text("existing", encoding="utf-8")
    result = run_init(str(target), "--name", "Acme", "--mailbox", "info@acme.example")
    assert result.returncode == 1
    assert "target is not empty" in result.stderr
    assert (target / "keep.txt").read_text(encoding="utf-8") == "existing"
