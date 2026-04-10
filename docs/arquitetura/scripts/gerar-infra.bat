@echo off
REM gerar-infra.bat — Gera o compendio de infraestrutura (ambientes, servidores, acessos)
cd /d "%~dp0\..\.."

if not exist ".venv\Scripts\python.exe" (
    echo.
    echo ^>  Ambiente virtual nao encontrado. Criando...
    python -m venv .venv
    echo ^>  Instalando dependencias...
    .venv\Scripts\pip install -r docs\arquitetura\scripts\requirements.txt
    echo.
)

.venv\Scripts\python.exe docs\arquitetura\scripts\gerar.py --tipo infraestrutura
pause
