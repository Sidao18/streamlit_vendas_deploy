
from pathlib import Path
from datetime import date, timedelta
import streamlit as st
import pandas as pd
import plotly.express as px

PERCENTUAL_COMISSAO = 0.08

st.set_page_config(layout="wide")

pasta_datasets = Path(__file__).parent.parent / 'datasets'
df_vendas = pd.read_csv('vendas.csv', decimal=',', sep=';', index_col=0,parse_dates=True)
df_filiais = pd.read_csv('filiais.csv', decimal=',', sep=';', index_col=0)
df_produtos = pd.read_csv('produtos.csv', decimal=',', sep=';', index_col=0)

df_produtos = df_produtos.rename(columns={'nome': 'produto'})
df_vendas = pd.merge(df_vendas.reset_index(), df_produtos[['produto', 'preco']],on='produto').set_index('data')
df_vendas['comissao'] = df_vendas['preco'] * PERCENTUAL_COMISSAO

col11, col12, col13 = st.columns([0.5, 0.25, 0.25])

col11.markdown('# Números Gerais')
data_inicio = st.sidebar.date_input("Data Inicial", date.today() - timedelta(days=7))
data_final = st.sidebar.date_input("Data Final", date.today() - timedelta(days=1))
df_vendas_corte = df_vendas[(df_vendas.index.date >= data_inicio) & (df_vendas.index.date <=data_final + timedelta(days=1))]
valor_vendas = f"R$ {df_vendas_corte['preco'].sum():.2f}"

col12.metric(label="Valor de vendas no período", value=valor_vendas)
col13.metric(label="Quantidade itens vendidos", value=df_vendas_corte['preco'].count())

if data_inicio <= data_final:
    st.divider()
col21, col22 = st.columns(2)
vendas_por_dia = df_vendas_corte.groupby(df_vendas_corte.index.date)['preco'].sum()
vendas_por_dia.name = 'Valor Vendas'

fig = px.line(vendas_por_dia)
col21.plotly_chart(fig)

analise_selecionada = st.sidebar.selectbox('Analisar:',['Filial', 'Vendedor', 'Produto'])
analise_selecionada = analise_selecionada.lower()

vendas_por_filial = df_vendas_corte.groupby(analise_selecionada)['preco'].sum().to_frame().reset_index()
fig = px.pie(vendas_por_filial, values='preco', names=analise_selecionada)
col22.plotly_chart(fig)
st.divider()