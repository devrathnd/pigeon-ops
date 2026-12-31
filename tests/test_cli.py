from __future__ import annotations

import json
from typing import TYPE_CHECKING

import pytest

from demo_tool import __version__
from demo_tool.cli import EXIT_OK, main

if TYPE_CHECKING:
    from _pytest.capture import CaptureFixture


def test_hello_plain(capsys: CaptureFixture[str]) -> None:
    assert main(["hello", "dev"]) == EXIT_OK
    assert capsys.readouterr().out.strip() == "Hello, dev!"


def test_hello_json_after_command(capsys: CaptureFixture[str]) -> None:
    assert main(["hello", "dev", "--json"]) == EXIT_OK
    assert json.loads(capsys.readouterr().out) == {"message": "Hello, dev!"}


def test_hello_json_before_command(capsys: CaptureFixture[str]) -> None:
    assert main(["--json", "hello", "dev"]) == EXIT_OK
    assert json.loads(capsys.readouterr().out) == {"message": "Hello, dev!"}


def test_quiet_suppresses_output(capsys: CaptureFixture[str]) -> None:
    assert main(["hello", "--quiet"]) == EXIT_OK
    assert capsys.readouterr().out == ""


def test_version(capsys: CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_missing_command_is_usage_error() -> None:
    with pytest.raises(SystemExit) as exc:
        main([])
    assert exc.value.code == 2
