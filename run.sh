#!/bin/bash
# Script de execução para Steam Market Analyzer
# Para Linux e macOS

echo "Steam Market Analyzer - Iniciando..."
echo "======================================"

# Verificar se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "Erro: Python 3 não encontrado. Instale Python 3.8 ou superior."
    exit 1
fi

# Verificar se as dependências estão instaladas
echo "Verificando dependências..."
python3 -c "import customtkinter, requests, bs4" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Instalando dependências..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "Erro ao instalar dependências. Verifique sua conexão e tente novamente."
        exit 1
    fi
fi

# Verificar se tkinter está disponível
python3 -c "import tkinter" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Erro: tkinter não encontrado."
    echo "Ubuntu/Debian: sudo apt-get install python3-tk"
    echo "macOS: brew install python-tk"
    exit 1
fi

# Executar o aplicativo
echo "Iniciando aplicativo..."
python3 main.py

echo "Aplicativo encerrado."

