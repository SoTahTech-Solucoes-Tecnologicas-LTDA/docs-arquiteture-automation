@echo off
REM gerar-arquitetura.bat — Gera os 3 documentos de arquitetura (geral, modular, funcional)
cd /d "%~dp0\..\..\.."

if not exist ".venv\Scripts\python.exe" (
    echo.
    echo ^>  Ambiente virtual nao encontrado. Criando...
    python -m venv .venv
    echo ^>  Instalando dependencias...
    .venv\Scripts\pip install -r docs\arquitetura\scripts\requirements.txt
    echo.
)

@echo off

echo Verificando Pandoc...
where pandoc >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Pandoc NAO encontrado
) else (
    echo ✔ Pandoc instalado
)

echo.

echo Verificando pdflatex...
where pdflatex >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ pdflatex NAO encontrado
) else (
    echo ✔ pdflatex instalado
)


set PYTHON=.venv\Scripts\python.exe

%PYTHON% docs\arquitetura\scripts\gerar.py --tipo arquitetura_geral
%PYTHON% docs\arquitetura\scripts\gerar.py --tipo arquitetura_modular --sem-diagramas
%PYTHON% docs\arquitetura\scripts\gerar.py --tipo arquitetura_funcional --sem-diagramas

pause
