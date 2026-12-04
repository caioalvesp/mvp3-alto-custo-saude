# ADR-002 — Definição do alvo e dos atributos de entrada

- **Data:** 2026-12-01
- **Status:** Aceito (o corte do alvo é provisório)
- **Depende de:** [ADR-001](ADR-001-dataset.md)

## Contexto

O ADR-001 escolheu o `insurance.csv` e transformou o custo (`charges`) num alvo binário "alto custo". Ficaram pendentes: (1) o ponto de corte do alvo; (2) quais atributos usar, dado o risco de viés de `sex` e `region`. O usuário pediu a opção **mais segura e conservadora** nas duas, por ser uma área nova para ele.

## Alternativas consideradas

**Corte do alvo**
| Opção | Proporção de "alto custo" | Avaliação |
|---|---|---|
| Mediana | 50% | Classes balanceadas, mas "metade é alto custo" não faz sentido de negócio |
| **Percentil 75** | 25% | Critério defensável ("quartil superior"); desbalanceamento moderado |
| Percentil 90 | 10% | Próximo da realidade de concentração de custo, mas com poucos exemplos da classe-alvo para aprender |
| Critério da operadora | ? | Ideal; depende de informação da empresa (pode não vir) |

**Atributos**
| Opção | Avaliação |
|---|---|
| Os 6 atributos | Maior poder preditivo potencial; risco de discriminação por sexo/região |
| **Remover `sex` e `region`** | Elimina o viés mais evidente; alinhado à regulação da saúde suplementar, que só admite diferenciação por faixa etária (a confirmar na fase do notebook) |

## Decisão

1. **Alvo:** `alto_custo = charges > percentil 75 de charges` (≈ US$ 16,7 mil). **Provisório:** será substituído se o usuário trouxer o critério usado na operadora.
2. **Atributos de entrada:** `age`, `bmi`, `children`, `smoker`. **Removidos:** `sex`, `region`.
3. **Métrica (direção, não valores):** F1 da classe "alto custo" como principal, com um recall mínimo como trava. Os thresholds numéricos serão definidos depois dos resultados do notebook (ADR futuro).

### Justificativa (nas palavras do usuário)

> "Vou no que você sugerir de mais seguro. Tô conservador nesse projeto pois é uma área nova, então vou no mais seguro também na ausência de viés."

## Consequências

- O formulário do front terá **4 campos**; o único categórico é `smoker` (sim/não) → pré-processamento mínimo.
- As classes ficam desbalanceadas (75/25) → **acurácia não serve como métrica principal**. Considerar `stratify` no holdout e `class_weight` nos modelos que suportam.
- O notebook deve justificar textualmente o corte e a remoção dos atributos (rende pontos em "documentação consistente" e alimenta o item 6).
- Possível perda de desempenho ao remover `sex`/`region`. É aceitável: na saúde, um modelo justo vale mais que alguns pontos de acurácia.

## O que aprendi

- **Métrica** é a forma de corrigir a prova do modelo; **threshold** é a nota mínima para ele passar no teste.
- Com classes desbalanceadas, a acurácia engana: um modelo que sempre diz "não" acerta 75% sem aprender nada.
- **Recall** mede quantos casos reais o modelo encontrou; **precisão** mede quantos dos apontados estavam certos. Qual pesa mais depende do custo de cada erro para o negócio.
