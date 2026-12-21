#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT="$(cd "$HERE/.." && pwd)"
cd "$PROJECT"
mkdir -p ../logs
python -m debtox_agent.weekly 2>&1 | tee -a ../logs/debtox-weekly.log
