from pydantic import BaseModel


class ErroSchema(BaseModel):
    """Define como uma mensagem de erro será representada."""

    mensagem: str
