#!/usr/bin/env bash
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
timeout 120 python3 -P "$DIR/run_job_a.py"
