
import streamlit as st
from datetime import datetime
import pandas as pd

df_vendas = pd.read_csv('vendas.csv',decimal=',', sep=';',index_col=0,parse_dates=True)
df_filial = pd.read_csv('filiais.csv', decimal=',', sep=';')
df_produto = pd.read_csv('produtos.csv', decimal=',', sep=';')

df_filial['cidade/estado'] = df_filial['cidade'] + '/' + df_filial['estado']
filiais = df_filial['cidade/estado'].to_list()
filiais_selecionadas = st.sidebar.selectbox(
                                    'Seleciona a Filial',
                                    filiais
                                    )

vendedores = df_filial.loc[df_filial['cidade/estado'] == filiais_selecionadas, 'vendedores'].iloc[0]
vendedores = vendedores.strip('][').replace("'", '').split(', ')
vendedores_selecionados = st.sidebar.selectbox(
                                'Selecione o vendedor',
                                vendedores
                                    )

produtos = df_produto['nome'].to_list()
produtos_selecionados = st.sidebar._selectbox(
                        'Selecione o produto',
                        produtos
                                    )
nome_cliente = st.sidebar.text_input(
                        'Nome do Cliene:'
)

genero_cliente = st.sidebar.selectbox(
                        'Selecione o Genero',
                        ['Masculino','Feminino']
                                    )

forma_pagamento = st.sidebar.selectbox(
                         'Selecione a forma de pagamento',
                         ['pix', 'credito', 'boleto']
                                    )

if st.sidebar.button('Adicionar nova venda'):
    df_vendas_adicionar = pd.DataFrame([[df_vendas['id_venda'].max()+1,
                                        filiais_selecionadas.split('/')[0],
                                        vendedores_selecionados,
                                        produtos_selecionados,
                                        nome_cliente,
                                        genero_cliente,
                                        forma_pagamento]])
    df_vendas_adicionar.index = [datetime.now()]
    df_vendas_adicionar.index.name = 'data'
    df_vendas_adicionar.columns = df_vendas.columns
    df_vendas = pd.concat([df_vendas, df_vendas_adicionar])
    df_vendas.to_csv('vendas.csv', decimal=',', sep=';')
    st.success('Venda adicionada!')

st.dataframe(df_vendas, height=800)

