#!/bin/bash
set -euo pipefail
exec /opt/homebrew/bin/python3 -I "$(dirname "$0")/web-previews.py"
