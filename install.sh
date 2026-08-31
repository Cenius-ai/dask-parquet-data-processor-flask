#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

echo "==> Upgrading pip toolchain …"
pip3 install --upgrade pip setuptools wheel --quiet

echo "==> Installing dependencies …"
pip3 install -r requirements.txt --quiet

echo "==> Installing dataproc CLI …"
pip3 install -e . --quiet

echo "==> Self-check: importing modules …"
python3 -c 'import src.generate; import src.store; import src.aggregate; import src.cli; print("All modules OK")'

echo ""
echo "Setup complete."
echo "  CLI:   dataproc run"
echo "  Web:   python3 app.py"
echo "  Test:  python3 -m pytest tests/ -v"
