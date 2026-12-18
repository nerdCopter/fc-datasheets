#!/bin/bash
# Build the Docling sandbox (outside any synced folder). Env: SANDBOX (default /tmp/docling-sandbox).
# Needs: uv and Python 3.12 (3.13 has no wheel for a Docling dependency). Optional: numactl. Installs no system packages.
set -e
SB=${SANDBOX:-/tmp/docling-sandbox}; mkdir -p "$SB"; cd "$SB"
uv venv --python 3.12 venv
uv pip install -p venv/bin/python --index-strategy unsafe-best-match \
  docling pypdf pypdfium2 cryptography torch torchvision --extra-index-url https://download.pytorch.org/whl/cpu
venv/bin/python -c "import docling,pypdf,pypdfium2,cryptography;print('sandbox ok')"
