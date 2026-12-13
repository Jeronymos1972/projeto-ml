from pathlib import Path

import pandas as pd
from sklearn.linear_model import LinearRegression


def carregar_dados(caminho):
    return pd.read_csv(Path(caminho))


def treinar_modelo(df):
    modelo = LinearRegression()
    modelo.fit(df[["diametro"]], df["preco"])
    return modelo


def prever_preco(modelo, diametro):
    entrada = pd.DataFrame({"diametro": [diametro]})
    return float(modelo.predict(entrada)[0])
