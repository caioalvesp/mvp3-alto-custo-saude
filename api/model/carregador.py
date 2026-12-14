import pandas as pd


class Carregador:
    def carregar_dados(self, caminho) -> pd.DataFrame:
        return pd.read_csv(caminho)
