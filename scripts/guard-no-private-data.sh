#!/usr/bin/env bash
# Pre-commit guard: refuse to commit anything that looks like private data.
# Wired up by .pre-commit-config.yaml (local hook "guard-no-private-data").
# Adjust FORBIDDEN / ALLOW to your project's layout; keep them in sync with .gitignore.
set -euo pipefail

# Regex (bash ERE) matched against the staged path. Anything matching is refused.
FORBIDDEN='(^|/)(data|secrets|\.env)(/|$)|\.(db|sqlite|sqlite3)$|(^|/)(credentials|client_secret)[^/]*\.json$|(^|/)[^/]*token[^/]*\.json$'
# Paths that are allowed to contain synthetic fixtures.
ALLOW='(^|/)(tests/fixtures|docs/examples)/'

status=0
while IFS= read -r f; do
  [[ -z "$f" ]] && continue
  if [[ "$f" =~ $ALLOW ]]; then continue; fi
  if [[ "$f" =~ $FORBIDDEN ]]; then
    echo "guard-no-private-data: refusing '$f' — looks like private data."
    echo "  If this is a synthetic file, move it under tests/fixtures/ or docs/examples/,"
    echo "  or edit scripts/guard-no-private-data.sh."
    status=1
  fi
done < <(git diff --cached --name-only --diff-filter=ACR)

exit "$status"
