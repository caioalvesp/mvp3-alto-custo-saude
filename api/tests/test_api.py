"""Testes da rota de predição: integração da API com o modelo embarcado."""

import pytest

from app import app


@pytest.fixture
def cliente():
    app.config["TESTING"] = True
    with app.test_client() as cliente:
        yield cliente


def test_fumante_de_meia_idade_e_alto_custo(cliente):
    resposta = cliente.post("/predicao", data={"idade": 45, "imc": 28.0, "filhos": 2, "fumante": "true"})
    assert resposta.status_code == 200
    assert resposta.get_json() == {"alto_custo": True, "resultado": "Alto custo"}


def test_nao_fumante_jovem_nao_e_alto_custo(cliente):
    resposta = cliente.post("/predicao", data={"idade": 30, "imc": 24.0, "filhos": 0, "fumante": "false"})
    assert resposta.status_code == 200
    assert resposta.get_json()["alto_custo"] is False


@pytest.mark.parametrize("campo, valor", [("idade", -5), ("imc", 200), ("filhos", -1), ("idade", "")])
def test_entrada_invalida_e_rejeitada(cliente, campo, valor):
    dados = {"idade": 45, "imc": 28.0, "filhos": 2, "fumante": "true", campo: valor}
    resposta = cliente.post("/predicao", data=dados)
    assert resposta.status_code == 422


def test_campo_ausente_e_rejeitado(cliente):
    resposta = cliente.post("/predicao", data={"idade": 45, "imc": 28.0, "filhos": 2})
    assert resposta.status_code == 422
