#!/usr/bin/env bash
# target/hboard_server as a real service: hero_proc runs it, the client target/work does the work. About 10 seconds.
set -euo pipefail
cd "$(dirname "$0")/.."
[ -x target/hboard_server ] && [ -x target/work ] || { echo "first: make build tools"; exit 1; }
exec python3 integration_test/run.py
