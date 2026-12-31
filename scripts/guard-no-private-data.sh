#!/usr/bin/env bash
# Pre-commit guard: refuse to commit anything that looks like private data.
# Wired up by .pre-commit-config.yaml (local hook "guard-no-private-data").
# The public kit must never contain real workspace data, secrets or generated digests.
# Keep FORBIDDEN in sync with .gitignore.
set -euo pipefail

# Secret/credential paths anywhere, plus private workspace data outside template/.
FORBIDDEN='(^|/)(\.env|opencode\.jsonc)(\.|$)|(^|/)(data|secrets|credentials)(/|$)|(^|/)\.obsidian(/|$)|\.(db|sqlite|sqlite3)$|(^|/)(client_secret|credentials)[^/]*\.json$|(^|/)[^/]*token[^/]*\.json$|^research/|^consulting/|^template/research/daily/(state|email_items)\.json(\..*)?$|^template/research/daily/archive/|^template/research/daily/research-brief-|^template/research/daily/20[0-9]{2}-[0-9]{2}-[0-9]{2}'
# Synthetic fixtures and examples are allowed.
ALLOW='^(tests/fixtures|docs/examples|examples)/'

status=0

check_file() {
  local f="$1"
  [[ -z "$f" ]] && return 0
  if [[ "$f" =~ $ALLOW ]]; then return 0; fi
  if [[ "$f" =~ $FORBIDDEN ]]; then
    echo "guard-no-private-data: refusing '$f' — looks like private data."
    echo "  If this is a synthetic file, move it under tests/fixtures/ or examples/,"
    echo "  or edit scripts/guard-no-private-data.sh."
    return 1
  fi
  return 0
}

# Pre-commit passes filenames as args; with no args fall back to staged files.
if (( $# > 0 )); then
  for f in "$@"; do
    check_file "$f" || status=1
  done
else
  while IFS= read -r f; do
    check_file "$f" || status=1
  done < <(git diff --cached --name-only --diff-filter=ACR)
fi

exit "$status"
