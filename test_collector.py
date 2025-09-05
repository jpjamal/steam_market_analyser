#!/usr/bin/env python3
"""
Script de teste para o coletor de dados do Steam Market Analyzer
"""

import sys
import time
from steam_market_collector import SteamMarketCollector

def test_collector():
    """Testa o coletor de dados."""
    print("=== Teste do Coletor de Dados ===")
    print("Iniciando teste...")
    
    try:
        # Criar instância do coletor
        collector = SteamMarketCollector()
        print("✓ Coletor criado com sucesso")
        
        # Testar coleta de uma página
        print("Coletando dados de 1 página...")
        start_time = time.time()
        
        collected_skins = collector.collect_data(num_pages=1, delay=2)
        
        end_time = time.time()
        duration = end_time - start_time
        
        print(f"✓ Coleta concluída em {duration:.2f} segundos")
        print(f"✓ Coletadas {len(collected_skins)} skins")
        
        if collected_skins:
            print("\nAmostra dos dados coletados:")
            for i, skin in enumerate(collected_skins[:5]):
                print(f"{i+1}. {skin['name']} - ${skin['price']:.2f} (Volume: {skin['volume']:,})")
        
        return True
        
    except Exception as e:
        print(f"✗ Erro no teste: {e}")
        return False

def test_analyzer():
    """Testa o analisador de dados."""
    print("\n=== Teste do Analisador de Dados ===")
    
    try:
        from steam_market_analyzer import SteamMarketAnalyzer
        
        # Criar instância do analisador (sem IA)
        analyzer = SteamMarketAnalyzer(use_ai=False)
        print("✓ Analisador criado com sucesso")
        
        # Verificar se há dados para analisar
        if not analyzer.skins_data:
            print("⚠ Nenhum dado encontrado. Execute primeiro o teste do coletor.")
            return False
        
        print(f"✓ Carregados {len(analyzer.skins_data)} skins para análise")
        
        # Testar análise de investimentos
        investments = analyzer.find_potential_investments(min_score=10.0, min_volume=10000)
        print(f"✓ Encontrados {len(investments)} potenciais investimentos")
        
        # Testar análise de alto valor
        high_value = analyzer.find_high_value_low_price_skins(price_threshold=5.0, volume_threshold=500)
        print(f"✓ Encontradas {len(high_value)} skins de alto valor")
        
        if investments:
            print("\nTop 3 investimentos:")
            for i, skin in enumerate(investments[:3]):
                print(f"{i+1}. {skin['name']} - Score: {skin['value_score']:.2f}")
        
        return True
        
    except Exception as e:
        print(f"✗ Erro no teste: {e}")
        return False

def main():
    """Executa todos os testes."""
    print("Steam Market Analyzer - Suite de Testes")
    print("=" * 50)
    
    # Teste do coletor
    collector_ok = test_collector()
    
    # Teste do analisador
    analyzer_ok = test_analyzer()
    
    # Resumo dos testes
    print("\n" + "=" * 50)
    print("RESUMO DOS TESTES:")
    print(f"Coletor: {'✓ PASSOU' if collector_ok else '✗ FALHOU'}")
    print(f"Analisador: {'✓ PASSOU' if analyzer_ok else '✗ FALHOU'}")
    
    if collector_ok and analyzer_ok:
        print("\n🎉 Todos os testes passaram! O aplicativo está funcionando corretamente.")
        return 0
    else:
        print("\n❌ Alguns testes falharam. Verifique os erros acima.")
        return 1

if __name__ == "__main__":
    sys.exit(main())

