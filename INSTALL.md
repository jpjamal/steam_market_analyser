# Guia de Instalação - Steam Market Analyzer

## Requisitos do Sistema

### Sistema Operacional
- Windows 10/11
- macOS 10.14 ou superior
- Linux (Ubuntu 18.04+ recomendado)

### Python
- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

## Instalação Passo a Passo

### 1. Verificar Python
```bash
python3 --version
# ou
python --version
```

Se Python não estiver instalado, baixe de: https://python.org/downloads/

### 2. Baixar o Projeto
Extraia o arquivo `steam_market_analyzer.zip` em uma pasta de sua escolha.

### 3. Instalar Dependências do Sistema

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install python3-tk python3-pip
```

#### macOS
```bash
# Instalar Homebrew se não tiver
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Instalar Python com tkinter
brew install python-tk
```

#### Windows
O tkinter já vem incluído com Python no Windows.

### 4. Instalar Dependências Python
```bash
cd steam_market_analyzer
pip install -r requirements.txt
```

### 5. Configurar API Gemini (Opcional)
Para usar o modo IA:

1. Acesse: https://makersuite.google.com/app/apikey
2. Crie uma API Key
3. Configure a variável de ambiente:

#### Linux/macOS
```bash
export GEMINI_API_KEY="sua_api_key_aqui"
```

#### Windows (PowerShell)
```powershell
$env:GEMINI_API_KEY="sua_api_key_aqui"
```

#### Windows (CMD)
```cmd
set GEMINI_API_KEY=sua_api_key_aqui
```

### 6. Executar o Aplicativo
```bash
python3 main.py
```

## Solução de Problemas

### Erro: "No module named 'tkinter'"
**Linux:**
```bash
sudo apt-get install python3-tk
```

**macOS:**
```bash
brew install python-tk
```

### Erro: "No display name and no $DISPLAY environment variable"
Este erro ocorre em sistemas sem interface gráfica. O aplicativo requer um ambiente desktop.

### Erro: "Permission denied"
**Linux/macOS:**
```bash
chmod +x main.py
```

### Erro de dependências
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### Problemas de conexão com Steam
- Verifique sua conexão com a internet
- Tente aumentar o delay nas configurações
- Execute em horários de menor tráfego

## Estrutura de Arquivos

```
steam_market_analyzer/
├── main.py                    # Arquivo principal
├── steam_market_collector.py  # Coleta de dados
├── steam_market_analyzer.py   # Análise de dados
├── steam_market_gui.py        # Interface gráfica
├── test_collector.py          # Testes
├── optimize_performance.py    # Otimização
├── requirements.txt           # Dependências
├── README.md                 # Documentação
├── INSTALL.md                # Este arquivo
└── data/                     # Dados coletados
```

## Primeiro Uso

1. Execute o aplicativo: `python3 main.py`
2. Configure o número de páginas (recomendado: 5)
3. Clique em "Coletar Dados"
4. Aguarde a coleta terminar
5. Clique em "Analisar Dados"
6. Explore os resultados nas abas

## Dicas de Performance

- Use delay de 2-3 segundos para melhor performance
- Colete dados em horários de menor tráfego
- Para grandes volumes, execute em lotes menores
- Monitore o uso de memória

## Suporte

Para problemas técnicos:
1. Verifique se todas as dependências estão instaladas
2. Execute os testes: `python3 test_collector.py`
3. Verifique os logs de erro
4. Consulte a documentação no README.md

