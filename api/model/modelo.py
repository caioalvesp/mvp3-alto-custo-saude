import pickle

import pandas as pd

from config import ATRIBUTOS


class Modelo:
    def carregar_modelo(self, caminho):
        # Um pickle pode executar código arbitrário: só carregar o arquivo versionado no repositório
        with open(caminho, "rb") as arquivo:
            return pickle.load(arquivo)

    def realizar_predicao(self, modelo, entrada: pd.DataFrame):
        return modelo.predict(entrada[ATRIBUTOS])
