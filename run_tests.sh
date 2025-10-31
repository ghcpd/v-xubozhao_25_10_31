#!/usr/bin/env bash
set -euo pipefail

if [ -d ".venv" ]; then
    # shellcheck disable=SC1091
    source .venv/bin/activate
fi

python -m unittest discover -s tests -p "test_*.py" -v

deactivate 2>/dev/null || true
