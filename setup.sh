#!/usr/bin/env bash
set -euo pipefail

PYTHON_BIN="${PYTHON:-python3}"

if [ ! -d ".venv" ]; then
    "$PYTHON_BIN" -m venv .venv
fi

# shellcheck disable=SC1091
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install --upgrade wheel setuptools
python -m pip install -r requirements.txt

python --version
python -m pip list

deactivate
