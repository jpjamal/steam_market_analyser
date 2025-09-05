@echo off
REM Script de execução para Steam Market Analyzer
REM Para Windows

echo Steam Market Analyzer - Iniciando...
echo ======================================

REM Verificar se Python está instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Erro: Python não encontrado. Instale Python 3.8 ou superior.
    echo Baixe em: https://python.org/downloads/
    pause
    exit /b 1
)

REM Verificar se as dependências estão instaladas
echo Verificando dependências...
python -c "import customtkinter, requests, bs4" >nul 2>&1
if %errorlevel% neq 0 (
    echo Instalando dependências...
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo Erro ao instalar dependências. Verifique sua conexão e tente novamente.
        pause
        exit /b 1
    )
)

REM Verificar se tkinter está disponível
python -c "import tkinter" >nul 2>&1
if %errorlevel% neq 0 (
    echo Erro: tkinter não encontrado.
    echo Reinstale Python com a opção "tcl/tk and IDLE" marcada.
    pause
    exit /b 1
)

REM Executar o aplicativo
echo Iniciando aplicativo...
python main.py

echo Aplicativo encerrado.
pause

