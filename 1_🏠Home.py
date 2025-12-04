
import streamlit as st
from datetime import datetime, timedelta, date
import pandas as pd

PERCENTUAL_COMISSAO = 0.08

df_vendas = pd.read_csv('vendas.csv', decimal=',', sep=';', index_col=0, parse_dates=True)
df_filial = pd.read_csv('filiais.csv', decimal=',', sep=';', index_col=0)
df_produtos = pd.read_csv('produtos.csv', decimal=',', sep=';', index_col=0)

df_produtos = df_produtos.rename(columns={'nome': 'produto'})
df_vendas = pd.merge(df_vendas.reset_index(), df_produtos[['produto', 'preco']],on='produto').set_index('data')
df_vendas['comissao'] = df_vendas['preco'] * PERCENTUAL_COMISSAO

st.markdown('# Números Gerais')

col11, col12 = st.columns(2)

data_inicio = st.sidebar.date_input("Data Inicial", date.today() - timedelta(days=851))
data_final = st.sidebar.date_input("Data Final", date.today() - timedelta(days=338))

df_vendas_corte = df_vendas[(df_vendas.index.date >= data_inicio) & (df_vendas.index.date <=data_final + timedelta(days=1))]
valor_vendas = f"R$ {df_vendas_corte['preco'].sum():.2f}"

col11.metric(label="Valor de vendas no período", value=valor_vendas)
col12.metric(label="Quantidade itens vendidos", value=df_vendas_corte['preco'].count())

if data_inicio <= data_final:
    st.divider()
    principal_filial = df_vendas_corte['filial'].value_counts().sort_values().index[-1]
    st.markdown(f'# Principal Filial: {principal_filial}')

col21, col22 = st.columns(2)
valor_vendas = f"R$ {df_vendas_corte[df_vendas_corte['filial'] ==
principal_filial]['preco'].sum():.2f}"

col21.metric(label=f"Valor de vendas de {principal_filial}", value=valor_vendas)
col22.metric(label="Quantidade itens vendidos",

value=df_vendas_corte[df_vendas_corte['filial'] == principal_filial]['preco'].count())

st.divider()

principal_vendedor = df_vendas_corte['vendedor'].value_counts().sort_values().index[-1]

st.markdown(f'# Principal Vendedor: {principal_vendedor}')

col31, col32 = st.columns(2)

valor_vendas = f"R$ {df_vendas_corte[df_vendas_corte['vendedor'] ==
principal_vendedor]['preco'].sum():.2f}"

col31.metric(label=f"Valor de vendas de {principal_vendedor}", value=valor_vendas)
valor_comissao = f"R$ {df_vendas_corte[df_vendas_corte['vendedor'] ==

principal_vendedor]['comissao'].sum():.2f}"
col32.metric(label=f"Comissão", value=valor_comissao)