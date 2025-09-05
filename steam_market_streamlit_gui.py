import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
from steam_market_collector import SteamMarketCollector
from steam_market_analyzer import SteamMarketAnalyzer

# Carrega as variáveis do arquivo .env
load_dotenv()

# --- Page Configuration ---
st.set_page_config(
    page_title="Steam Market Analyzer",
    page_icon="📊",
    layout="wide"
)

# --- State Management ---
if 'status_message' not in st.session_state:
    st.session_state.status_message = "Pronto para começar."
if 'log_messages' not in st.session_state:
    st.session_state.log_messages = []
if 'investments_df' not in st.session_state:
    st.session_state.investments_df = None
if 'high_value_df' not in st.session_state:
    st.session_state.high_value_df = None
if 'ai_report' not in st.session_state:
    st.session_state.ai_report = ""
if 'search_result' not in st.session_state:
    st.session_state.search_result = None

# --- Helper Functions ---
def log(message):
    """Adds a message to the log with a timestamp."""
    st.session_state.log_messages.insert(0, f"[{pd.Timestamp.now().strftime('%H:%M:%S')}] {message}")

def clear_results():
    """Clears all stored results and resets the status."""
    st.session_state.investments_df = None
    st.session_state.high_value_df = None
    st.session_state.ai_report = ""
    st.session_state.search_result = None
    st.session_state.status_message = "Resultados limpos. Pronto para uma nova análise."
    st.session_state.log_messages = []
    log("Resultados e logs foram limpos.")

# --- UI Layout ---
st.title("📊 Steam Market Analyzer")
st.caption(st.session_state.status_message)

with st.expander("Ver Logs da Sessão"):
    log_container = st.container(height=200)
    for message in st.session_state.log_messages:
        log_container.text(message)

# --- Search Result Display ---
if st.session_state.search_result:
    st.subheader("Resultado da Busca Específica")
    item = st.session_state.search_result[0]
    st.success(f"Item encontrado: **{item.get('name')}**")
    col1, col2 = st.columns(2)
    col1.metric("Preço", f"${item.get('price', 0):,.2f}")
    col2.metric("Volume", f"{item.get('volume', 0):,}")
    st.divider()

# --- Sidebar for Controls ---
with st.sidebar:
    st.header("Busca Específica")
    search_term = st.text_input("Nome do Item", placeholder="Ex: AK-47 | Redline")
    if st.button("Buscar Item", use_container_width=True):
        if search_term:
            st.session_state.status_message = f"Buscando por '{search_term}'..."
            st.session_state.search_term_to_process = search_term
            st.rerun()
        else:
            st.toast("Por favor, digite o nome de um item.")

    st.divider()

    st.header("Análise em Massa")
    pages_to_collect = st.number_input(
        "Número de páginas para coletar", min_value=1, max_value=100, value=5,
        help="Define o número de páginas a serem buscadas no Steam Community Market."
    )
    use_ai = st.toggle("Análise com IA (Gemini)", value=False, help="Usa a API do Gemini para gerar um relatório.")

    st.header("Ações")
    if st.button("Coletar Dados", type="primary", use_container_width=True):
        clear_results()
        st.session_state.status_message = "Iniciando coleta de dados..."
        st.rerun()

    if st.button("Analisar Dados", use_container_width=True):
        st.session_state.search_result = None
        st.session_state.status_message = "Iniciando análise..."
        st.rerun()

    if st.button("Limpar Resultados", use_container_width=True):
        clear_results()
        st.rerun()

# --- Business Logic ---
if st.session_state.get("search_term_to_process"):
    term = st.session_state.search_term_to_process
    st.session_state.search_term_to_process = None
    log(f"Iniciando busca por '{term}'.")
    with st.spinner(f"Buscando por '{term}'..."):
        try:
            collector = SteamMarketCollector()
            search_result = collector.search_item(term)
            if search_result:
                st.session_state.search_result = search_result
                st.session_state.status_message = f"✅ Item '{term}' encontrado!"
                log(f"Item '{term}' encontrado com preço ${search_result[0]['price']}.")
                collector.append_data(search_result)
            else:
                st.session_state.search_result = None
                st.session_state.status_message = f"❌ Item '{term}' não encontrado."
                log(f"Item '{term}' não encontrado no mercado.")
                st.warning(f"Nenhum resultado para '{term}'. Verifique o nome e tente novamente.")
        except Exception as e:
            st.session_state.status_message = f"❌ Erro na busca: {e}"
            log(f"ERRO na busca: {e}")
            st.error(f"Erro ao buscar item: {e}")
    st.rerun()

if st.session_state.status_message == "Iniciando coleta de dados...":
    log(f"Iniciando coleta de dados para {pages_to_collect} página(s).")
    with st.spinner(f"Coletando dados de {pages_to_collect} página(s)..."):
        try:
            collector = SteamMarketCollector()
            collected_skins = collector.collect_data(num_pages=pages_to_collect, delay=2)
            st.session_state.status_message = f"✅ Coleta concluída! {len(collected_skins)} skins encontradas."
            log(f"Coleta finalizada. {len(collected_skins)} skins salvas em 'data/steam_market_data.json'.")
        except Exception as e:
            st.session_state.status_message = f"❌ Erro na coleta: {e}"
            log(f"ERRO na coleta: {e}")
            st.error(f"Erro ao coletar dados: {e}")
    st.rerun()

if st.session_state.status_message == "Iniciando análise...":
    log("Iniciando análise de dados.")
    with st.spinner("Analisando dados..."):
        try:
            analyzer = SteamMarketAnalyzer(use_ai=use_ai, api_key=os.getenv("GEMINI_API_KEY"))
            if not analyzer.skins_data:
                log("AVISO: Nenhum dado para analisar.")
                st.warning("Nenhum dado para analisar. Colete os dados primeiro.")
                st.stop()

            log("Analisando potenciais investimentos...")
            investments = analyzer.find_potential_investments(min_score=10.0, min_volume=10000)
            st.session_state.investments_df = pd.DataFrame(investments) if investments else pd.DataFrame()
            log(f"Encontrados {len(st.session_state.investments_df)} potenciais investimentos.")

            log("Analisando skins de alto valor...")
            high_value = analyzer.find_high_value_low_price_skins(price_threshold=10.0, volume_threshold=500)
            st.session_state.high_value_df = pd.DataFrame(high_value) if high_value else pd.DataFrame()
            log(f"Encontradas {len(st.session_state.high_value_df)} skins de alto valor.")

            if use_ai:
                log("Gerando relatório com IA...")
                if investments:
                    st.session_state.ai_report = analyzer.analyze_with_ai(investments[:5])
                    log("Relatório de IA gerado com sucesso.")
                else:
                    st.session_state.ai_report = "Nenhuma skin encontrada para gerar relatório de IA."

            st.session_state.status_message = "✅ Análise concluída!"
            log("Análise finalizada.")
        except Exception as e:
            st.session_state.status_message = f"❌ Erro na análise: {e}"
            log(f"ERRO na análise: {e}")
            st.error(f"Erro ao analisar dados: {e}")
    st.rerun()

# --- Main Area for Results ---
tab1, tab2, tab3 = st.tabs(["📈 Potenciais Investimentos", "💎 Alto Valor", "🤖 Relatório IA"])

with tab1:
    st.header("Potenciais Investimentos")
    if st.session_state.investments_df is not None:
        if not st.session_state.investments_df.empty:
            st.dataframe(st.session_state.investments_df.style.format({"price": "${:,.2f}", "value_score": "{:,.2f}"}))
        else:
            st.info("Nenhum potencial investimento encontrado.")
    else:
        st.info("Clique em 'Analisar Dados' para ver os resultados.")

with tab2:
    st.header("Skins de Alto Valor")
    if st.session_state.high_value_df is not None:
        if not st.session_state.high_value_df.empty:
            st.dataframe(st.session_state.high_value_df.style.format({"price": "${:,.2f}"}))
        else:
            st.info("Nenhuma skin de alto valor encontrada.")
    else:
        st.info("Clique em 'Analisar Dados' para ver os resultados.")

with tab3:
    st.header("Relatório de Análise com IA")
    if use_ai:
        if st.session_state.ai_report:
            st.markdown(st.session_state.ai_report)
        else:
            st.info("Clique em 'Analisar Dados' com a IA ativada para gerar um relatório.")
    else:
        st.warning("Ative a 'Análise com IA (Gemini)' para usar este recurso.")