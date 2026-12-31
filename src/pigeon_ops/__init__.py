"""pigeon-ops — Agent-run inbox operations workspace: daily brief, commitments ledger, and growth research in plain Markdown."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("pigeon-ops")
except PackageNotFoundError:  # running from a source checkout without installing
    __version__ = "0.0.0"

__all__ = ["__version__"]
