from pathlib import Path

PASTA_ML = Path(__file__).resolve().parent / "ml"
CAMINHO_MODELO = PASTA_ML / "modelo_alto_custo.pkl"
CAMINHO_DADOS_TESTE = PASTA_ML / "teste_alto_custo.csv"

# Mesma ordem de colunas usada no treinamento
ATRIBUTOS = ["age", "bmi", "children", "smoker"]
ALVO = "alto_custo"
