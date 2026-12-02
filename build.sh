#!/usr/bin/env bash
# Build every font format into dist/.
# Needs: fontforge (with Python) and `pip install -r requirements.txt`.
set -euo pipefail
cd "$(dirname "$0")"

VERSION="${FONT_VERSION:-1.0.0}"
PYTHON="${PYTHON:-python3}"

fontforge -lang=py -script scripts/generate.py "$VERSION" dist
"$PYTHON" scripts/webfonts.py dist
