#!/usr/bin/env bash
set -euo pipefail
timeout 60 python3 -P "$(dirname "$0")/run_item5.py"
