#!/bin/bash
set -eu
cd "$(dirname "$0")"
if [ -n "${PYTHONOPTIMIZE:-}" ]; then echo "Desative PYTHONOPTIMIZE"; exit 2; fi
case "$1" in
 painel) exec python -m streamlit run app.py --server.headless true --server.address localhost --browser.gatherUsageStats false ;;
 dados) python fetch.py; python build.py; python finance.py ;;
 compacto) ;;
 *) exit 1;;
esac
python compact.py
python model.py
python test.py
python resumo.py
