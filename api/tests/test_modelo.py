"""Teste de desempenho do modelo embarcado: thresholds definidos no ADR-004."""

import pytest

from config import ALVO, ATRIBUTOS, CAMINHO_DADOS_TESTE, CAMINHO_MODELO
from model import Avaliador, Carregador, Modelo

RECALL_MINIMO = 0.70
F1_MINIMO = 0.75


@pytest.fixture(scope="module")
def metricas():
    dados = Carregador().carregar_dados(CAMINHO_DADOS_TESTE)
    modelo = Modelo().carregar_modelo(CAMINHO_MODELO)
    return Avaliador().avaliar(modelo, dados[ATRIBUTOS], dados[ALVO])


def test_recall_minimo(metricas):
    assert metricas["recall"] >= RECALL_MINIMO


def test_f1_minimo(metricas):
    assert metricas["f1"] >= F1_MINIMO
