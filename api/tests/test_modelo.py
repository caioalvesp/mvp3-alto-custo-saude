"""Teste de desempenho do modelo embarcado (ver ADR-004).

Se o arquivo do modelo for substituído por um com desempenho abaixo dos
mínimos, estes testes falham e o modelo não deve ser implantado.
"""

import pytest

from config import ALVO, ATRIBUTOS, CAMINHO_DADOS_TESTE, CAMINHO_MODELO
from model import Avaliador, Carregador, Modelo

RECALL_MINIMO = 0.70
F1_MINIMO = 0.75


@pytest.fixture(scope="module")
def metricas():
    """Avalia o modelo embarcado no conjunto de teste exportado pelo notebook."""
    dados = Carregador().carregar_dados(CAMINHO_DADOS_TESTE)
    modelo = Modelo().carregar_modelo(CAMINHO_MODELO)
    return Avaliador().avaliar(modelo, dados[ATRIBUTOS], dados[ALVO])


def test_recall_minimo(metricas):
    # Recall mínimo definido no ADR-004
    assert metricas["recall"] >= RECALL_MINIMO


def test_f1_minimo(metricas):
    # F1 mínimo definido no ADR-004
    assert metricas["f1"] >= F1_MINIMO
