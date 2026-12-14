import pickle

import pandas as pd

from config import ATRIBUTOS


class Modelo:
    def carregar_modelo(self, caminho):
        """Carrega o pipeline exportado pelo notebook.

        Atenção: carregar um pickle pode executar código arbitrário. Só carregue
        o arquivo versionado neste repositório, nunca um arquivo enviado por usuário.
        """
        with open(caminho, "rb") as arquivo:
            return pickle.load(arquivo)

    def realizar_predicao(self, modelo, entrada: pd.DataFrame):
        """Retorna a classe prevista (1 = alto custo, 0 = não) para cada linha da entrada."""
        return modelo.predict(entrada[ATRIBUTOS])
