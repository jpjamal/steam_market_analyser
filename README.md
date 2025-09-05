# Steam Market Analyzer

Um aplicativo Python completo que analisa skins do mercado Steam para identificar oportunidades de valorização, com interface gráfica animada e integração opcional com IA.

## Funcionalidades

### 🔍 Análise de Mercado
- **Coleta de dados sem timeout**: Sistema inteligente que evita bloqueios da Steam
- **Análise de valorização**: Algoritmos para identificar skins com potencial de crescimento
- **Detecção de oportunidades**: Encontra skins de alto valor vendendo mais barato

### 🤖 Integração com IA
- **Modo duplo**: Funciona com ou sem IA
- **Análises avançadas**: Usa Gemini AI para relatórios detalhados
- **Insights inteligentes**: Recomendações baseadas em análise de dados

### 🎨 Interface Moderna
- **Design responsivo**: Interface gráfica moderna com tema escuro
- **Animações suaves**: Barras de progresso e transições animadas
- **Organização por abas**: Resultados organizados em categorias

## Instalação

### Pré-requisitos
- Python 3.8 ou superior
- Sistema operacional: Windows, macOS ou Linux

### Dependências do Sistema (Linux/Ubuntu)
```bash
sudo apt-get update
sudo apt-get install python3-tk
```

### Instalação das Dependências Python
```bash
pip install -r requirements.txt
```

## Configuração

### Para usar o modo IA (opcional)
1. Obtenha uma API Key do Google Gemini
2. Configure a variável de ambiente:
   ```bash
   export GEMINI_API_KEY="sua_api_key_aqui"
   ```

## Uso

### Executar o aplicativo
```bash
python3 main.py
```

### Interface do usuário
1. **Configurar páginas**: Defina quantas páginas do mercado coletar (padrão: 5)
2. **Ativar IA**: Use o switch para ativar/desativar análises com IA
3. **Coletar dados**: Clique em "Coletar Dados" para buscar informações do mercado
4. **Analisar**: Clique em "Analisar Dados" para processar as informações
5. **Visualizar resultados**: Navegue pelas abas para ver os resultados

### Abas de resultados
- **Potenciais Investimentos**: Skins com melhor score de valorização
- **Alto Valor**: Skins caras com bom volume de vendas
- **Relatório IA**: Análise detalhada gerada pela IA (se ativada)

## Estrutura do Projeto

```
steam-market-analyzer/
├── main.py                    # Arquivo principal
├── steam_market_collector.py  # Módulo de coleta de dados
├── steam_market_analyzer.py   # Módulo de análise
├── steam_market_gui.py        # Interface gráfica
├── requirements.txt           # Dependências
├── README.md                 # Este arquivo
└── data/                     # Diretório de dados (criado automaticamente)
    └── steam_market_data.json # Dados coletados
```

## Como Funciona

### Coleta de Dados
- Acessa o Mercado da Comunidade Steam via web scraping
- Implementa delays inteligentes para evitar timeouts
- Extrai informações de preço, volume e nome das skins
- Salva dados em formato JSON para análise posterior

### Análise de Valorização
- **Score de valor**: Calcula baseado na relação volume/preço
- **Filtros inteligentes**: Remove itens com dados insuficientes
- **Ranking**: Ordena por potencial de valorização

### Integração com IA
- Envia dados selecionados para o Gemini AI
- Gera relatórios com insights e recomendações
- Analisa tendências e riscos de mercado

## Limitações e Considerações

### Rate Limiting
- O aplicativo implementa delays para respeitar os limites da Steam
- Recomenda-se não executar coletas muito frequentes
- Para grandes volumes de dados, considere executar em horários de menor tráfego

### Precisão dos Dados
- Os dados são coletados em tempo real do mercado público
- Preços podem variar rapidamente
- Recomenda-se verificar manualmente antes de investimentos

### Uso da IA
- Requer API Key válida do Google Gemini
- Consome créditos da API conforme uso
- Análises são baseadas nos dados fornecidos, não em informações externas

## Aviso Legal

Este aplicativo é apenas para fins educacionais e de pesquisa. Não constitui aconselhamento financeiro. Sempre faça sua própria pesquisa antes de fazer investimentos no mercado Steam.

## Suporte

Para problemas ou sugestões, verifique:
1. Se todas as dependências estão instaladas
2. Se a conexão com a internet está funcionando
3. Se a API Key do Gemini está configurada corretamente (para modo IA)

## Licença

Este projeto foi desenvolvido com Manus AI e é fornecido como está, sem garantias.

