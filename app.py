import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(layout="wide")

st.title("📊 Dashboard IPCA (Banco Central)")

# =========================
# CARREGAR DADOS DA API
# =========================

url = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.4447/dados?formato=csv"

df = pd.read_csv(url, sep=";")

# corrigir nomes
df.columns = ["data", "valor"]

# converter tipos
df["data"] = pd.to_datetime(df["data"], dayfirst=True)
df["valor"] = pd.to_numeric(df["valor"], errors="coerce")

# remover vazios
df = df.dropna()

# =========================
# MÉTRICAS
# =========================

col1, col2, col3 = st.columns(3)

col1.metric("Média", f"{df['valor'].mean():.2f}%")
col2.metric("Volatilidade", f"{df['valor'].std():.2f}")
col3.metric("Acumulado",
            f"{((1 + df['valor']/100).prod() - 1) * 100:.2f}%")

# =========================
# GRÁFICO
# =========================

fig, ax = plt.subplots()
ax.plot(df["data"], df["valor"])

st.pyplot(fig)