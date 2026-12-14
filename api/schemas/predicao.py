from pydantic import BaseModel, Field


class PredicaoSchema(BaseModel):
    """Dados do beneficiário enviados para a predição.

    As faixas de valores são validadas antes de chamar o modelo: sem isso,
    valores vazios ou absurdos gerariam uma predição sem nenhum erro.
    """

    idade: int = Field(..., ge=18, le=120, description="Idade em anos", examples=[45])
    imc: float = Field(..., gt=10, lt=80, description="Índice de massa corporal", examples=[28.5])
    filhos: int = Field(..., ge=0, le=20, description="Número de filhos/dependentes", examples=[2])
    fumante: bool = Field(..., description="O beneficiário é fumante?", examples=[True])


class PredicaoViewSchema(BaseModel):
    """Resultado da predição devolvido ao front-end."""

    alto_custo: bool
    resultado: str


def apresenta_predicao(alto_custo: bool) -> dict:
    """Monta a resposta da predição."""
    resultado = "Alto custo" if alto_custo else "Não é alto custo"
    return PredicaoViewSchema(alto_custo=alto_custo, resultado=resultado).model_dump()
