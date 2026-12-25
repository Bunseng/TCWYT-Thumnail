#!/bin/bash
# Build one or more thumbnails: bash build.sh configs/axe.json [configs/drow-ranger.json ...]
# Sets up Python in /tmp the first time and after a restart.
set -e
cd "$(dirname "$0")"
[ $# -gt 0 ] || { echo "Usage: bash build.sh configs/<hero>.json"; exit 1; }
PY=/tmp/thumb-venv/bin/python
if ! "$PY" -c 'import cv2, numpy, PIL' 2>/dev/null; then
  echo "Setting up Python..."
  python3 -m venv /tmp/thumb-venv
  /tmp/thumb-venv/bin/pip install -q --disable-pip-version-check -r requirements.txt
fi
for c in "$@"; do "$PY" make_thumb.py "$c"; done
