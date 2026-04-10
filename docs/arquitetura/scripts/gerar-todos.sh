#!/bin/bash
# gerar-todos.sh — Gera todos os tipos de documento
# Execute a partir da raiz do projeto ou de qualquer pasta.

cd "$(dirname "$0")/../../.." || exit 1

# Cria o ambiente virtual e instala dependências se ainda não existir
if [ ! -f ".venv/bin/python" ]; then
    echo ""
    echo "▶  Ambiente virtual não encontrado. Criando..."
    python3 -m venv .venv
    echo "▶  Instalando dependências..."
    .venv/bin/pip install -r docs/arquitetura/scripts/requirements.txt
    echo "▶  Ambiente pronto!"
    echo ""
fi

PYTHON=".venv/bin/python"

echo ""
echo "▶  Gerando TODOS os documentos..."
echo "   Projeto: $(basename "$PWD")"
echo "   Python: $PYTHON"
echo ""

$PYTHON docs/arquitetura/scripts/gerar.py --tipo todos
