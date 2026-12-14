# ADR-004 — Thresholds do teste de desempenho (PyTest)

**Status:** aceito (provisório; validar com a área de negócio)
**Data:** 2026-12-14

## Contexto

A rubrica pede um teste automatizado que impeça a implantação de um modelo que não atenda aos requisitos de desempenho. Para isso, é preciso fixar **métricas** e **valores mínimos** (*thresholds*).

O critério de negócio ("quantos beneficiários de alto custo o modelo precisa identificar para o programa de prevenção valer a pena?") não pôde ser obtido na operadora: a definição de alto custo e as metas do programa ficam com áreas às quais não houve acesso.

Desempenho do modelo escolhido (CART, profundidade 3) no conjunto de teste (seção 9 do notebook): F1 = 0,797, recall = 0,731, precisão = 0,875, acurácia = 0,907.

## Decisão

O teste usa o conjunto de teste exportado pelo notebook (`teste_alto_custo.csv`, 268 pessoas que o modelo nunca viu) e exige:

| Métrica | Mínimo | Por quê |
|---|:-:|---|
| **Recall** (classe alto custo) | **0,70** | Trava contra o erro mais caro, o falso negativo: identificar pelo menos 7 de cada 10 beneficiários de alto custo. |
| **F1** (classe alto custo) | **0,75** | Impede que um modelo "compre" recall chamando todos de alto custo, o que derrubaria a precisão. |

A acurácia **não** é usada: com 75% de casos "não alto custo", um modelo que sempre responde "não" teria 0,75 sem identificar ninguém.

Os mínimos ficam **um pouco abaixo** do desempenho atual. O objetivo é barrar um modelo substituto claramente pior, sem reprovar um modelo equivalente por diferenças de centésimos.

## Consequências

- Trocar o arquivo do modelo por um com recall < 0,70 ou F1 < 0,75 faz o teste falhar.
- Os valores são técnicos e provisórios: em uso real, devem ser revistos com a gestão de contas médicas, a partir do custo de um falso negativo frente ao custo de um convite desnecessário para o programa.
