#!/bin/bash
# gerar-infra.sh — Gera o compêndio de infraestrutura (ambientes, servidores, acessos)
cd "$(dirname "$0")/../../.." || exit 1

if [ ! -f ".venv/bin/python" ]; then
    echo ""
    echo "▶  Ambiente virtual não encontrado. Criando..."
    python3 -m venv .venv
    .venv/bin/pip install -r docs/arquitetura/scripts/requirements.txt
    echo ""
fi

.venv/bin/python docs/arquitetura/scripts/gerar.py --tipo infraestrutura
