import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime, timedelta

# ------------------ CONFIGURAÇÕES INICIAIS ------------------ #
st.set_page_config(page_title="Dashboard da Bolsa de Valores", layout="wide")
st.title("📈 Dashboard da Bolsa de Valores em Tempo Real")

# ------------------ SELEÇÃO DE AÇÕES ------------------ #
st.sidebar.header("Configurações")
acoes_default = ["PETR4.SA", "VALE3.SA", "ITUB4.SA", "BBDC4.SA", "MGLU3.SA"]
acoes = st.sidebar.multiselect("Selecione as ações para monitorar:", 
        options=acoes_default, 
        default=acoes_default[:3])

periodo = st.sidebar.selectbox("Período de análise:", ["1d", "5d", "1mo", "3mo", "6mo", "1y"])
intervalo = st.sidebar.selectbox("Intervalo:", ["1m", "5m", "15m", "30m", "1h", "1d"])

st.sidebar.markdown("---")
st.sidebar.write("💡 Dica: selecione menos ações para carregar mais rápido.")

# ------------------ COLETA DE DADOS ------------------ #
@st.cache_data(ttl=300)
def obter_dados(tickers, periodo, intervalo):
    dados = yf.download(tickers, period=periodo, interval=intervalo, group_by="ticker")
    return dados

if not acoes:
    st.warning("Selecione pelo menos uma ação.")
    st.stop()

dados = obter_dados(acoes, periodo, intervalo)

# ------------------ VISUALIZAÇÃO ------------------ #
for acao in acoes:
    st.subheader(f"📊 {acao}")
    df = dados[acao].reset_index()
    
    # Gráfico interativo de preços
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['Datetime'], y=df['Close'], mode='lines', name='Fechamento'))
    fig.update_layout(title=f"Variação de preço: {acao}",
            xaxis_title="Tempo",
            yaxis_title="Preço (R$)",
            height=400)
    
    st.plotly_chart(fig, use_container_width=True)

    # Tabela de últimas cotações
    st.write("Últimos valores:")
    st.dataframe(df.tail(5))

st.success("✅ Dados atualizados automaticamente a cada 5 minutos.")
