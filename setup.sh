#!/usr/bin/env bash
# Bootstrap the development environment (idempotent — safe to re-run at any time).
#   1. ensures uv is available (installs it to ~/.local/bin if missing)
#   2. uv sync: creates .venv, installs the package + dev dependency group
#   3. installs the pre-commit git hooks
# Requires: bash, curl, python3 3.11+. Works on Linux, macOS and WSL.
set -euo pipefail
cd "$(dirname "$0")"

PYTHON_MIN="3.11"

# --- 1. uv -------------------------------------------------------------------
UV=""
for candidate in "$(command -v uv 2>/dev/null || true)" "$HOME/.local/bin/uv"; do
  if [ -n "$candidate" ] && [ -x "$candidate" ]; then UV="$candidate"; break; fi
done
if [ -z "$UV" ]; then
  echo "uv not found — installing to ~/.local/bin (official standalone installer) ..."
  curl -LsSf https://astral.sh/uv/install.sh | env UV_INSTALL_DIR="$HOME/.local/bin" UV_NO_MODIFY_PATH=1 sh
  if [ -x "$HOME/.local/bin/uv" ]; then
    UV="$HOME/.local/bin/uv"
  else
    # Fallback: install uv into a throwaway venv's pip (no network installer available).
    echo "Standalone installer failed — falling back to pip install uv ..."
    python3 -m venv .bootstrap-venv
    .bootstrap-venv/bin/python3 -m pip install -q uv
    UV="$PWD/.bootstrap-venv/bin/uv"
  fi
fi
export UV_CACHE_DIR="${UV_CACHE_DIR:-$HOME/.cache/uv}"

# --- 2. dependencies ---------------------------------------------------------
if ! python3 -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 11) else 1)' 2>/dev/null; then
  echo "No system Python >= $PYTHON_MIN found — uv will download a managed Python."
fi
"$UV" sync --group dev

# --- 3. git hooks ------------------------------------------------------------
if [ -d .git ] || git rev-parse --git-dir >/dev/null 2>&1; then
  "$UV" run pre-commit install
else
  echo "Not a git repository — skipping pre-commit hook installation."
fi

echo "Ready. Try:  uv run pytest    |    python3 scripts/init_workspace.py --help"
