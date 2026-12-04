# ADR-003 — Alinhamento do notebook ao material da disciplina

- **Data:** 2026-12-03
- **Status:** Aceito
- **Depende de:** [ADR-002](ADR-002-alvo-e-atributos.md)

## Contexto

O notebook de referência da disciplina (`ESSI_Aula2.ipynb`, Profs. Marcos Kalinowski e Tatiana Escovedo) cobre exatamente as etapas pedidas pelo roteiro do MVP3: holdout estratificado, validação cruzada estratificada (10 partições), linha base com KNN/CART/NB/SVM, pipelines com dados originais/padronizados/normalizados, `GridSearchCV`, finalização e simulação com dados não vistos. Para reduzir riscos na correção, o usuário optou por seguir o vocabulário e a estrutura desse material, registrando explicitamente cada desvio.

## Decisão

**Seguir o material:** a estrutura das seções e os nomes delas; `seed = 7`; teste de 20%; `StratifiedKFold` com 10 partições; os nomes `KNN`, `CART`, `NB`, `SVM` e os sufixos `-orig`, `-padr`, `-norm`; comparação por boxplot; exportação com `pickle`; a seção "Simulando a aplicação do modelo em dados não vistos".

**Desvios justificados:**

| Desvio | Material | Nosso notebook | Motivo |
|---|---|---|---|
| Métrica de otimização | `scoring='accuracy'` | `scoring='f1'`, com a acurácia exibida ao lado | Classes 75/25: a acurácia premia o modelo que ignora a classe minoritária (ADR-002) |
| Modelo final | Retreinado com **todo** o dataset | Treinado **só com o conjunto de treino** | O teste PyTest precisa de dados que o modelo nunca viu; retreinar com tudo deixaria a avaliação otimista |
| Exportação | Scaler e modelo separados | **Pipeline inteiro** (scaler + modelo) num único `.pkl` | A API aplica a mesma transformação do treino, sem risco de esquecer o scaler |

**Descartado:** um modelo de referência "preguiçoso" (`DummyClassifier`), por não fazer parte do material (decisão do usuário).

### Justificativa (nas palavras do usuário)

> "Vou pegar os notebooks de exemplo dos professores pra gente nivelar por eles, acho mais seguro." / "Concordo com tudo, mas tira o modelo preguiçoso."

## Consequências

- O professor reconhece a estrutura do notebook; os desvios aparecem explicados em células de texto.
- O conjunto de teste do holdout é exportado junto com o modelo, para ser usado pelo PyTest.
- A estrutura OO da `ESSI_Aula3b.ipynb` (`Carregador`, `PreProcessador`, `Modelo`, `Avaliador`) fica como referência para o back-end.

## O que aprendi

- Alinhar com o material de quem avalia reduz o risco, mas cada desvio precisa de um *porquê* explícito.
- O modelo usado para medir o desempenho não pode ter visto os dados de teste. Senão a nota mede memória, não generalização.
