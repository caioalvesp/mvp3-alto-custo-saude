import pandas as pd


class Carregador:
    def carregar_dados(self, caminho) -> pd.DataFrame:
        """Carrega um arquivo CSV e o retorna como DataFrame."""
        return pd.read_csv(caminho)
