
import streamlit as st
import pandas as pd

# Proximos passos colocar um calendario

df_vendas = pd.read_csv('vendas.csv',
                        decimal=',',
                        sep=';',
                        index_col=0
                        )

colunas = list(df_vendas.columns)
colunas_selecionadas = st.sidebar.multiselect(
                        'Selecione as colunas',
                         colunas,
                         colunas
                        )

st.sidebar.divider()
col1, col2 = st.sidebar.columns([0.5, 0.5])
colunas_filtro = col1.selectbox('Selecione a coluna',
                                [c for c in colunas if not c in 'id_vendas']
                                )

opcoes_filtro = list(df_vendas[colunas_filtro].unique())
opcaoes_filtro_selecionada = col2.multiselect(
                                              'Selecione os valores',
                                              opcoes_filtro  
)
col11, col12 = st.sidebar.columns([0.5, 0.5])
col12.button('Limpar')
if col11.button('Filtrar'):
    st.dataframe(df_vendas[df_vendas[colunas_filtro].isin(opcaoes_filtro_selecionada)]
                 [colunas_selecionadas], 
                 height=800)

