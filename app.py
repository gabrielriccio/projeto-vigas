import streamlit as st
from src.modelo import Viga, Apoio, CargaDistribuida, MomentoConcentrado , CargaPontual
from src.solver import calcular_esforcos_internos, calcular_reacoes
from src.diagramas import plotar_diagramas

st.title("Análise Estrutural de Vigas Isostáticas")

st.sidebar.header("Parâmetros da Viga")
comprimento = st.sidebar.number_input("Comprimento da viga (m)", 0.00, 50.00, step = 0.00)
