import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Confere Ponto CONTARE", layout="wide")

st.title("🧾 Confere Ponto CONTARE – Auditor de Ponto e Folha de Pagamento")

st.sidebar.header("⚙️ Configurações")
modo = st.sidebar.selectbox(
    "Escolha o modo de operação:",
    ["Apuração Simples", "Conferência Comparativa", "Relatório de Variáveis de Todos os Colaboradores"]
)

uploaded_files = st.file_uploader(
    "📤 Envie os arquivos de ponto, planilhas ou PDFs (múltiplos formatos aceitos):",
    accept_multiple_files=True
)

if uploaded_files:
    st.success(f"✅ {len(uploaded_files)} arquivos recebidos para análise.")
    st.info("🔄 Iniciando processamento...")

    # Exemplo fictício de dados processados
    resultados = pd.DataFrame({
        "Colaborador": ["João Silva", "Maria Souza"],
        "Horas Trabalhadas": [176, 182],
        "Horas Extras 100% (FDS/Feriado)": [12, 8],
        "Horas Intrajornada Devidas": [3, 2],
        "Adicional Noturno (50%)": [4, 6],
        "Horas Negativas": [0, 2],
        "Saldo Final (Crédito/Débito)": [15, 14]
    })

    if modo == "Apuração Simples":
        st.subheader("📊 Resultado da Apuração Simples")
        st.dataframe(resultados)

    elif modo == "Conferência Comparativa":
        st.subheader("🔍 Conferência Comparativa")
        st.dataframe(resultados)
        st.info("Comparação com planilha do cliente será adicionada nesta seção.")

    elif modo == "Relatório de Variáveis de Todos os Colaboradores":
        st.subheader("📋 Relatório Consolidado de Variáveis")
        relatorio = pd.melt(
            resultados,
            id_vars=["Colaborador"],
            var_name="Tipo de Variável",
            value_name="Quantidade (h)"
        )
        st.dataframe(relatorio)

        st.download_button(
            "📥 Exportar Relatório Consolidado (Excel)",
            relatorio.to_csv(index=False).encode("utf-8"),
            "relatorio_variaveis_colaboradores.csv",
            "text/csv"
        )
else:
    st.warning("⚠️ Envie pelo menos um arquivo para iniciar a apuração.")
