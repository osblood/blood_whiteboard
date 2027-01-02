#!/usr/bin/env bash
# The main work in the window, on the real server, off the screen. PICTURES=<folder> keeps what it saw
set -e
cd "$(dirname "$0")/.."
make --no-print-directory -C ../blood_lib build-mcp
ui/test/window_test.py target/hboard_ui ${PICTURES:-}
