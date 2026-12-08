#!/usr/bin/env bash
# Run the Streamlit app (Linux/macOS). Run ./setup.sh first.
set -euo pipefail

cd "$(dirname "$0")"

if [ ! -x .venv/bin/python ]; then
    echo "Virtual environment belum tersedia. Jalankan ./setup.sh terlebih dahulu."
    exit 1
fi

exec .venv/bin/python -m streamlit run app.py "$@"
