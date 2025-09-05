#!/usr/bin/env python3
"""
Steam Market Analyzer
Um aplicativo Python para analisar skins do mercado Steam e identificar oportunidades de valorização.

Funcionalidades:
- Coleta de dados do Mercado Steam sem timeout
- Análise de skins com potencial de valorização
- Identificação de skins de alto valor vendendo mais barato
- Modo com/sem IA usando Gemini para análises avançadas
- Interface gráfica moderna com animações

Autor: Desenvolvido com Manus AI
"""

import sys
import os

# Adicionar o diretório atual ao path para importar os módulos
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from steam_market_gui import SteamMarketGUI

def main():
    """Função principal do aplicativo."""
    print("Iniciando Steam Market Analyzer...")
    print("Desenvolvido com Manus AI")
    print("-" * 50)
    
    try:
        app = SteamMarketGUI()
        app.run()
    except KeyboardInterrupt:
        print("\nAplicativo encerrado pelo usuário.")
    except Exception as e:
        print(f"Erro ao executar o aplicativo: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

