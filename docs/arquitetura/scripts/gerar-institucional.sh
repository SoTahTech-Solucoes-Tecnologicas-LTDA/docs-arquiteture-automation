#!/bin/bash
# gerar-institucional.sh — Gera o documento institucional (A1/A2) para assinatura
cd "$(dirname "$0")/../../.." || exit 1

if [ ! -f ".venv/bin/python" ]; then
    echo ""
    echo "▶  Ambiente virtual não encontrado. Criando..."
    python3 -m venv .venv
    .venv/bin/pip install -r docs/arquitetura/scripts/requirements.txt
    echo ""
fi

.venv/bin/python docs/arquitetura/scripts/gerar.py --tipo institucional
