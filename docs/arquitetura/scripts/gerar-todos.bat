@echo off
REM gerar-todos.bat — Gera todos os tipos de documento
REM Execute a partir da raiz do projeto ou de qualquer pasta.

cd /d "%~dp0\..\..\.."

REM Cria o ambiente virtual e instala dependencias se ainda nao existir
if not exist ".venv\Scripts\python.exe" (
    echo.
    echo ^>  Ambiente virtual nao encontrado. Criando...
    python -m venv .venv
    echo ^>  Instalando dependencias...
    .venv\Scripts\pip install -r docs\arquitetura\scripts\requirements.txt
    echo ^>  Ambiente pronto!
    echo.
)

set PYTHON=.venv\Scripts\python.exe

echo.
echo ^>  Gerando TODOS os documentos...
echo    Projeto: %CD%
echo    Python: %PYTHON%
echo.

%PYTHON% docs\arquitetura\scripts\gerar.py --tipo todos

pause
