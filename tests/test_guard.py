from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / "scripts" / "guard-no-private-data.sh"


def git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=repo,
        capture_output=True,
        text=True,
        check=False,
    )


def run_guard(repo: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["bash", str(SCRIPT)],
        cwd=repo,
        capture_output=True,
        text=True,
        check=False,
    )


@pytest.mark.skipif(sys.platform == "win32", reason="guard hook is a bash script")
def test_guard_rejects_private_paths_and_allows_examples(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    assert git(repo, "init", "-q").returncode == 0
    assert git(repo, "config", "user.email", "test@example.com").returncode == 0
    assert git(repo, "config", "user.name", "Test").returncode == 0

    bad = [
        "opencode.jsonc",
        "template/research/daily/state.json",
        "template/research/daily/2026-01-15.md",
        "research/products.md",
        "data/export.csv",
    ]
    for rel in bad:
        path = repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("x", encoding="utf-8")
    assert git(repo, "add", "-f", *bad).returncode == 0
    refused = run_guard(repo)
    assert refused.returncode == 1
    for rel in bad:
        assert rel in refused.stdout

    # Direct filename arguments (how pre-commit invokes the hook) behave the same.
    direct = subprocess.run(
        ["bash", str(SCRIPT), *bad],
        cwd=repo,
        capture_output=True,
        text=True,
        check=False,
    )
    assert direct.returncode == 1
    for rel in bad:
        assert rel in direct.stdout

    good_repo = tmp_path / "good"
    good_repo.mkdir()
    assert git(good_repo, "init", "-q").returncode == 0
    good = [
        "template/research/daily/state.example.json",
        "tests/fixtures/state.json",
        "examples/email-2026-01-15.html",
    ]
    for rel in good:
        path = good_repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("{}", encoding="utf-8")
    assert git(good_repo, "add", "-f", *good).returncode == 0
    allowed = run_guard(good_repo)
    assert allowed.returncode == 0, allowed.stdout + allowed.stderr
