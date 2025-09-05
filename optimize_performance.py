#!/usr/bin/env python3
"""
Script de otimização de performance para o Steam Market Analyzer
"""

import time
import json
import os
from steam_market_collector import SteamMarketCollector
from steam_market_analyzer import SteamMarketAnalyzer

def benchmark_collector():
    """Testa a performance do coletor."""
    print("=== Benchmark do Coletor ===")
    
    collector = SteamMarketCollector()
    
    # Teste com diferentes delays
    delays = [2, 3, 5]
    results = {}
    
    for delay in delays:
        print(f"Testando com delay de {delay}s...")
        start_time = time.time()
        
        try:
            collected_skins = collector.collect_data(num_pages=1, delay=delay)
            end_time = time.time()
            duration = end_time - start_time
            
            results[delay] = {
                'duration': duration,
                'skins_count': len(collected_skins),
                'success': True
            }
            
            print(f"  ✓ Sucesso: {len(collected_skins)} skins em {duration:.2f}s")
            
        except Exception as e:
            results[delay] = {
                'duration': 0,
                'skins_count': 0,
                'success': False,
                'error': str(e)
            }
            print(f"  ✗ Erro: {e}")
    
    # Recomendação
    successful_tests = {k: v for k, v in results.items() if v['success']}
    if successful_tests:
        best_delay = min(successful_tests.keys(), key=lambda x: successful_tests[x]['duration'])
        print(f"\n💡 Recomendação: Use delay de {best_delay}s para melhor performance")
    
    return results

def benchmark_analyzer():
    """Testa a performance do analisador."""
    print("\n=== Benchmark do Analisador ===")
    
    analyzer = SteamMarketAnalyzer(use_ai=False)
    
    if not analyzer.skins_data:
        print("⚠ Nenhum dado encontrado para análise")
        return {}
    
    # Teste de diferentes parâmetros
    test_cases = [
        {'min_score': 10.0, 'min_volume': 10000},
        {'min_score': 50.0, 'min_volume': 50000},
        {'min_score': 100.0, 'min_volume': 100000}
    ]
    
    results = {}
    
    for i, params in enumerate(test_cases):
        print(f"Teste {i+1}: min_score={params['min_score']}, min_volume={params['min_volume']}")
        
        start_time = time.time()
        investments = analyzer.find_potential_investments(**params)
        end_time = time.time()
        
        duration = end_time - start_time
        results[i] = {
            'params': params,
            'duration': duration,
            'results_count': len(investments)
        }
        
        print(f"  ✓ {len(investments)} resultados em {duration:.4f}s")
    
    return results

def optimize_data_storage():
    """Otimiza o armazenamento de dados."""
    print("\n=== Otimização de Armazenamento ===")
    
    data_file = "./data/steam_market_data.json"
    
    if not os.path.exists(data_file):
        print("⚠ Arquivo de dados não encontrado")
        return
    
    # Verificar tamanho do arquivo
    file_size = os.path.getsize(data_file)
    print(f"Tamanho atual do arquivo: {file_size} bytes")
    
    # Carregar e analisar dados
    with open(data_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print(f"Número de registros: {len(data)}")
    
    # Verificar duplicatas
    names = [item.get('name', '') for item in data]
    unique_names = set(names)
    duplicates = len(names) - len(unique_names)
    
    if duplicates > 0:
        print(f"⚠ Encontradas {duplicates} duplicatas")
        
        # Remover duplicatas
        seen = set()
        unique_data = []
        for item in data:
            name = item.get('name', '')
            if name not in seen:
                seen.add(name)
                unique_data.append(item)
        
        # Salvar dados otimizados
        backup_file = data_file + ".backup"
        os.rename(data_file, backup_file)
        
        with open(data_file, 'w', encoding='utf-8') as f:
            json.dump(unique_data, f, ensure_ascii=False, separators=(',', ':'))
        
        new_size = os.path.getsize(data_file)
        saved_space = file_size - new_size
        
        print(f"✓ Duplicatas removidas")
        print(f"✓ Novo tamanho: {new_size} bytes")
        print(f"✓ Espaço economizado: {saved_space} bytes")
    else:
        print("✓ Nenhuma duplicata encontrada")

def main():
    """Executa todos os benchmarks e otimizações."""
    print("Steam Market Analyzer - Otimização de Performance")
    print("=" * 60)
    
    # Benchmark do coletor
    collector_results = benchmark_collector()
    
    # Benchmark do analisador
    analyzer_results = benchmark_analyzer()
    
    # Otimização de armazenamento
    optimize_data_storage()
    
    # Resumo e recomendações
    print("\n" + "=" * 60)
    print("RESUMO E RECOMENDAÇÕES:")
    
    # Recomendações do coletor
    successful_tests = {k: v for k, v in collector_results.items() if v.get('success', False)}
    if successful_tests:
        best_delay = min(successful_tests.keys(), key=lambda x: successful_tests[x]['duration'])
        print(f"📊 Coletor: Use delay de {best_delay}s para melhor performance")
    
    # Recomendações do analisador
    if analyzer_results:
        fastest_test = min(analyzer_results.values(), key=lambda x: x['duration'])
        print(f"📊 Analisador: Parâmetros mais rápidos: {fastest_test['params']}")
    
    print("\n💡 Dicas gerais:")
    print("  - Execute coletas em horários de menor tráfego")
    print("  - Monitore o uso de memória para grandes volumes de dados")
    print("  - Considere implementar cache para dados frequentemente acessados")
    print("  - Use delays maiores se encontrar muitos timeouts")

if __name__ == "__main__":
    main()

