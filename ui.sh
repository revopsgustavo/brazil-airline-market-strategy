#!/bin/bash
set -eu
mkdir -p raw
export STREAMLIT_SERVER_PORT=${STREAMLIT_SERVER_PORT:-8501}
./run.sh painel >raw/server 2>&1 & pid=$!
trap 'kill "$pid"' EXIT
sleep 3
python check_ui.py
echo "OK Chromium • painel, simulador, previsão e seleção vazia"
