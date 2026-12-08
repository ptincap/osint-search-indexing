#!/usr/bin/env bash
# Setup for Linux/macOS: creates .venv and installs requirements.txt.
set -euo pipefail

cd "$(dirname "$0")"

PYTHON_BIN="${PYTHON:-python3}"

if [ ! -d .venv ]; then
    "$PYTHON_BIN" -m venv .venv
fi

.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt

echo "Setup selesai. Jalankan aplikasi dengan: ./run.sh"
