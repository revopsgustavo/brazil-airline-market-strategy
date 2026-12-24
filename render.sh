#!/bin/bash
set -eu
mkdir -p raw/final
if [ -e raw/receipt.json ]; then mv raw/receipt.json "raw/prior-$(date +%s).json"; fi
if [ -e raw/final/valid.pptx ]; then mv raw/final/valid.pptx "raw/final/prior-$(date +%s).pptx"; fi
python story.py
node --check deck.mjs
node deck.mjs >raw/node 2>&1
cp raw/final/valid.pptx malha.pptx
soffice -env:UserInstallation=file://$PWD/raw/lo --headless --convert-to pdf malha.pptx
