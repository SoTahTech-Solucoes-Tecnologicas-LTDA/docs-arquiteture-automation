#!/bin/bash
# gerar-arquitetura.sh — Gera os 3 documentos de arquitetura (geral, modular, funcional)
cd "$(dirname "$0")/../../.." || exit 1

if [ ! -f ".venv/bin/python" ]; then
    echo ""
    echo "▶  Ambiente virtual não encontrado. Criando..."
    python3 -m venv .venv
    .venv/bin/pip install -r docs/arquitetura/scripts/requirements.txt
    echo ""
fi

PYTHON=".venv/bin/python"

$PYTHON docs/arquitetura/scripts/gerar.py --tipo arquitetura_geral
$PYTHON docs/arquitetura/scripts/gerar.py --tipo arquitetura_modular --sem-diagramas
$PYTHON docs/arquitetura/scripts/gerar.py --tipo arquitetura_funcional --sem-diagramas
