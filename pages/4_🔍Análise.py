
import pandas as pd
import streamlit as st

PERCENTUAL_COMISSAO = 0.8

df_vendas = pd.read_csv('vendas.csv', decimal=',', sep=';', index_col=0, parse_dates=True)
df_filial = pd.read_csv('filiais.csv', decimal=',', sep=';', index_col=0, parse_dates=True)
df_produtos = pd.read_csv('produtos.csv', decimal=',', sep=';', index_col=0, parse_dates=True)

df_produtos = df_produtos.rename(columns={'nome': 'produto'})
df_vendas = pd.merge(df_vendas.reset_index(), df_produtos[['produto','preco']], on='produto').set_index('data')

df_vendas['comissao'] = df_vendas['preco'] * PERCENTUAL_COMISSAO
df_vendas['dia_da_semana'] = df_vendas.index.dayofweek
df_vendas['dia_da_semana'] = df_vendas['dia_da_semana'].map({
                                                            0: 'segunda-feira',
                                                            1: 'terça_feira',
                                                            2: 'quarta-feira',
                                                            3: 'quinta-feira',
                                                            4: 'sexta-feira',
                                                            5: 'sábado',
                                                            6: 'domingo'    
                                                            })

colunas_analise = ['filial', 'vendedor', 'produto', 'dia_da_semana']
colunas_valor = ['preco', 'comissao']
funcoes_agg = {'soma': 'sum', 'contagem': 'count'}

index_selecionado = st.sidebar.multiselect('Selecione os Índices',colunas_analise)
coluna_selecionado = st.sidebar.multiselect('Selecione as Colunas', 
                                            [c for c in colunas_analise if not c in index_selecionado])
                                            
valor_selecionado = st.sidebar.selectbox('Selecione a anaise',
                                         colunas_valor)

metrica_selecionada = st.sidebar.selectbox('Selecione a meterica',
                                           funcoes_agg.keys())

if len(index_selecionado) > 0 and len(coluna_selecionado) > 0:
    metrica_selecionada = funcoes_agg[metrica_selecionada]
    vendas_pivotada = pd.pivot_table(df_vendas, index=index_selecionado,
                                     columns=coluna_selecionado, values=valor_selecionado, aggfunc=metrica_selecionada)
    vendas_pivotada['Total Geral'] = vendas_pivotada.sum(axis=1)
    vendas_pivotada.loc['Tota Geral', ::] = vendas_pivotada.sum(axis=0).to_list()

    st.dataframe(vendas_pivotada)
