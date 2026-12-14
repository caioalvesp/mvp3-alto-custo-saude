# MVP3: Predição de beneficiários de alto custo em planos de saúde

MVP da sprint **Qualidade de Software, Segurança e Sistemas Inteligentes** (Pós-graduação em Engenharia de Software, PUC-Rio).

Um modelo de *machine learning* classifica se um beneficiário de plano de saúde tende a se tornar de **alto custo** (entre os 25% mais caros), a partir de **idade, IMC, número de filhos e tabagismo**. A ideia é apoiar a operadora no **convite para programas de prevenção** (por exemplo, antitabagismo). O modelo fica embarcado numa aplicação full stack e é protegido por um teste automatizado de desempenho.

## Estrutura do repositório

```
├── notebook/   # Notebook do Colab: criação, avaliação e exportação do modelo
├── api/        # Back-end Flask com o modelo embarcado e os testes (PyTest)
├── front/      # Front-end (HTML, CSS e JavaScript) com o formulário de predição
└── docs/adr/   # Registro das decisões de projeto (ADRs)
```

## Notebook de machine learning

[Abrir no Google Colab](https://colab.research.google.com/github/caioalvesp/mvp3-alto-custo-saude/blob/main/notebook/mvp3_alto_custo_saude.ipynb)

O notebook carrega o dataset por URL e roda do início ao fim sem configuração. Ele cobre:

- holdout estratificado (80/20);
- padronização e normalização;
- KNN, Árvore de Classificação, Naive Bayes e SVM com validação cruzada e *pipelines*;
- otimização de hiperparâmetros;
- avaliação no conjunto de teste;
- exportação do modelo com `pickle`;
- análise de resultados;
- uma seção sobre desenvolvimento de software seguro.

**Dataset:** [*Medical Cost Personal Dataset*](https://github.com/stedy/Machine-Learning-with-R-datasets) (1.338 registros, simulado a partir de estatísticas dos EUA; não contém pessoas reais).

**Modelo escolhido:** árvore de decisão com profundidade 3. Os quatro algoritmos empataram tecnicamente, e a árvore foi escolhida por ser interpretável. No conjunto de teste, obteve F1 = 0,80 e recall = 0,73. **Limitação conhecida:** o modelo não detecta não fumantes de alto custo (detalhes nas seções 9 e 13 do notebook).

## Como executar a aplicação

Pré-requisito: Python 3.12.

### 1. Back-end (API)

```bash
cd api
python -m venv venv
source venv/bin/activate        # no Windows: venv\Scripts\activate
pip install -r requirements.txt
flask run --port 5000
```

A documentação interativa (Swagger, Redoc ou RapiDoc) fica em [http://localhost:5000](http://localhost:5000).

| Rota | Método | Descrição |
|---|---|---|
| `/` | `GET` | Redireciona para a documentação |
| `/predicao` | `POST` | Recebe `idade`, `imc`, `filhos` e `fumante` e devolve se o beneficiário é de alto custo |

### 2. Front-end

Com a API rodando, em outro terminal:

```bash
cd front
python -m http.server 8080
```

Abra [http://localhost:8080](http://localhost:8080), preencha o formulário e clique em **Prever**. Também é possível abrir o `front/index.html` direto no navegador.

### 3. Testes automatizados

```bash
cd api
pytest -v
```

- **`tests/test_modelo.py`:** o **teste de desempenho do modelo**. Avalia o modelo embarcado nas 268 pessoas do conjunto de teste exportado pelo notebook e exige **recall ≥ 0,70** e **F1 ≥ 0,75** ([ADR-004](docs/adr/ADR-004-thresholds-do-teste.md)). Se o arquivo do modelo for substituído por um com desempenho inferior, o teste falha e impede a implantação.
- **`tests/test_api.py`:** testes da rota de predição, incluindo a rejeição de entradas inválidas.

## Decisões de projeto

| ADR | Decisão |
|---|---|
| [ADR-001](docs/adr/ADR-001-dataset.md) | Escolha do dataset |
| [ADR-002](docs/adr/ADR-002-alvo-e-atributos.md) | Definição de "alto custo" (percentil 75) e dos atributos (sexo e região removidos) |
| [ADR-003](docs/adr/ADR-003-alinhamento-material-da-disciplina.md) | Alinhamento com o material da disciplina e desvios justificados |
| [ADR-004](docs/adr/ADR-004-thresholds-do-teste.md) | Métricas e valores mínimos do teste de desempenho |

## Desenvolvimento de software seguro

A reflexão completa está na **seção 12 do notebook**. Em resumo:

- **Dados sensíveis:** dados de saúde são dados pessoais sensíveis (LGPD, art. 11). Em uso real, aplicar supressão de identificadores, pseudonimização, generalização (idade em faixas etárias da ANS) e minimização. Só dados fictícios entram em código versionado.
- **Uso ético:** o modelo apoia programas de prevenção. Ele **não pode** ser usado para seleção de risco, vedada pela ANS (Súmula Normativa nº 27/2015).
- **Na aplicação:**
  - a API valida a faixa de cada campo antes de chamar o modelo (Pydantic);
  - a API não armazena nem registra em log os dados recebidos;
  - a API só carrega o arquivo do modelo versionado no repositório, porque um `pickle` de origem desconhecida pode executar código malicioso.

## Vídeo de apresentação

*(link a ser incluído)*
