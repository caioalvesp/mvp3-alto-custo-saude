import pandas as pd
from flask import redirect
from flask_cors import CORS
from flask_openapi3 import Info, OpenAPI, Tag

from config import CAMINHO_MODELO
from model import Modelo
from schemas import ErroSchema, PredicaoSchema, PredicaoViewSchema, apresenta_predicao

info = Info(title="API de predição de beneficiários de alto custo", version="1.0.0")
app = OpenAPI(__name__, info=info)
CORS(app)

documentacao_tag = Tag(name="Documentação", description="Documentação da API: Swagger, Redoc ou RapiDoc")
predicao_tag = Tag(name="Predição", description="Classificação de beneficiários com o modelo embarcado")

# O modelo é carregado uma única vez, na inicialização da API
modelo_ml = Modelo()
pipeline = modelo_ml.carregar_modelo(CAMINHO_MODELO)


@app.get("/", tags=[documentacao_tag])
def home():
    """Redireciona para /openapi, tela de escolha do estilo de documentação."""
    return redirect("/openapi")


@app.post(
    "/predicao",
    tags=[predicao_tag],
    responses={"200": PredicaoViewSchema, "422": ErroSchema},
)
def prever(form: PredicaoSchema):
    """Classifica um beneficiário como de alto custo ou não.

    Os dados recebidos são usados apenas para o cálculo: não são armazenados nem registrados em log.
    """
    entrada = pd.DataFrame(
        [
            {
                "age": form.idade,
                "bmi": form.imc,
                "children": form.filhos,
                "smoker": int(form.fumante),
            }
        ]
    )
    alto_custo = bool(modelo_ml.realizar_predicao(pipeline, entrada)[0])
    return apresenta_predicao(alto_custo), 200
