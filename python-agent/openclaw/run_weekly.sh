#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT="$(cd "$HERE/.." && pwd)"
PYTHON="$PROJECT/.venv/bin/python"
cd "$PROJECT"
if [ ! -x "$PYTHON" ]; then
  echo "Python virtual environment not found. Create it with: python3 -m venv .venv"
  exit 1
fi
mkdir -p ../logs
"$PYTHON" -m debtox_agent.weekly 2>&1 | tee -a ../logs/debtox-weekly.log
