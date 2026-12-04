# ADR-001 — Dataset do MVP3: custo médico → beneficiário de alto custo

- **Data:** 2026-12-01
- **Status:** Aceito
- **Fase:** Brainstorm (WORKFLOW.md, fase 1)

## Contexto

O MVP3 exige um dataset de **classificação** que não tenha sido usado na disciplina de Eng. de Software para Sistemas Inteligentes (lá foram usados Pima Indians Diabetes e Iris). O dataset precisa carregar por URL no Colab, ser viável para KNN/Árvore/NB/SVM com otimização de hiperparâmetros e ter poucas colunas de entrada, para caber num formulário do front. Também deve permitir uma reflexão concreta sobre software seguro (item 6).

Perfil do usuário: interesse em games e música; trabalha numa operadora de planos de saúde; prefere dados públicos, limpos e numéricos.

## Alternativas consideradas

| Opção | Resumo | Por que não foi escolhida |
|---|---|---|
| **A. Medical Cost (`insurance.csv`)** | ~1,3 mil pessoas, 6 atributos; alvo derivado "alto custo" | — escolhida |
| B. LoL Diamond Ranked (10 min) | ~10 mil partidas, ~40 atributos numéricos; alvo `blueWins` | Item 6 fraco; exige seleção forte de atributos para o formulário |
| C. Spotify Hit Predictor | Atributos de áudio; alvo hit/flop | Entrada artificial no formulário (métricas calculadas pelo Spotify); item 6 fraco |
| D. UCI Heart Disease | ~300 pacientes, 13 atributos clínicos | Muito batido em tutoriais; poucos dados; 13 campos técnicos |

Também foi avaliado (e descartado) reaproveitar o **produto** GameLog: o roteiro pede uma aplicação que faça *somente* carga do modelo → entrada → predição, num repositório único. O **código e os padrões** do MVP1/MVP2 (Flask + flask-openapi3 + Pydantic, CSS, padrão de fetch/erros, Dockerfiles, logger) serão reaproveitados.

## Decisão

Usar o **Medical Cost Personal Dataset** (`insurance.csv`), transformando o problema original de regressão (`charges`) em **classificação binária: beneficiário de alto custo (sim/não)**.

- Fonte: `https://raw.githubusercontent.com/stedy/Machine-Learning-with-R-datasets/master/insurance.csv` (verificado em 01/12: 1.338 linhas, 7 colunas, sem valores vazios). Origem: livro *Machine Learning with R* (Brett Lantz), dados **simulados** a partir de estatísticas demográficas do censo dos EUA.
- Atributos: `age`, `sex`, `bmi`, `children`, `smoker`, `region` (3 categóricos).

### Justificativa (nas palavras do usuário)

> "Vou de A, tem a ver com meu trabalho na operadora."

## Consequências

**Positivas**
- História forte no notebook (2 pts): prever alto custo é um problema real de operadoras (gestão de sinistralidade, programas de prevenção).
- Item 6 concreto: dados de saúde são **dados pessoais sensíveis** (LGPD, art. 11). Dá para discutir anonimização, minimização e viés.
- Formulário com só 6 campos; treino rápido no Colab.

**Negativas / riscos**
- O alvo é **derivado**: o corte de "alto custo" é uma decisão que precisa ser justificada no notebook (ver decisões pendentes).
- Pré-processamento leve de categóricas (one-hot encoding).
- **Viés:** usar `sex` e `region` como preditores é eticamente delicado na saúde suplementar. Precisa ser discutido no notebook e possivelmente testado com e sem esses atributos.
- A URL é de um repositório de terceiros → copiar o CSV para o repositório do MVP3 e apontar para lá.

**Decisões pendentes** (vão para ADRs futuros ou para o plano do notebook)
1. Critério do alvo: percentil 75 (~US$ 16,7 mil)? Mediana? Outro? Isso define o balanceamento das classes.
2. Manter ou remover `sex`/`region` dos preditores.
3. Métrica principal e threshold do teste PyTest (acurácia? recall da classe "alto custo"?).

## O que aprendi

- Um problema de regressão pode virar classificação discretizando o alvo, mas o ponto de corte é uma **decisão de negócio**, não técnica.
- Reaproveitar **código e padrões** é diferente de reaproveitar o **produto**. Forçar um produto existente num requisito novo aumenta o escopo e o risco.
- Na rubrica, conhecer o domínio do problema vale mais que a sofisticação do dataset.
