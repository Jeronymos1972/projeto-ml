from pathlib import Path

import streamlit as st

from projeto_ml.model import carregar_dados, prever_preco, treinar_modelo


ARQUIVO_DADOS = Path(__file__).resolve().parent / "pizzas.csv"
df = carregar_dados(ARQUIVO_DADOS)
modelo = treinar_modelo(df)

st.title("Previsão de Preço de Pizzas")
st.write("Este aplicativo prevê o preço de uma pizza com base no seu diâmetro.")  
st.divider()

diametro = st.number_input("Digite o diâmetro da pizza (em cm):")

if diametro:
    preco_previsto = prever_preco(modelo, diametro)
    st.write(f"O preço previsto para uma pizza de {diametro:.2f} cm é R${preco_previsto:.2f}")
    st.balloons()
    