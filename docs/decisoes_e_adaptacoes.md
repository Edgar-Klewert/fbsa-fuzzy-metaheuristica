# Decisões de implementação e adaptações

| # | Item | Artigo | Nossa decisão | Impacto esperado |
|---|---|---|---|---|
| 1 | Funções de pertinência | Só gráficos (Figs. 3–5) | Valores lidos dos gráficos: Iteração B[0,0,0.42] M[0.08,0.5,0.92] A[0.58,1,1]; $c$ B[0.7,0.7,1.45] M[0.85,1.6,2.35] A[1.75,2.5,2.5] | Pequeno: diferenças de poucos centésimos nos vértices |
| 2 | $P$ e $FL$ do BSA | Não informados | Valores do BSA original: $P\sim U[0.8,1]$, $FL\sim U[0.5,0.9]$ | Pode explicar parte da diferença no BSA de referência |
| 3 | Produtores × *scroungers* | "Maior reserva produz, menor segue" | Metade com melhor aptidão = produtores | Pode diferir do código de Meng (divisão por índice) |
| 4 | Atualização da memória | Não detalhada | Síncrona: todas as aves se movem e depois a memória é atualizada (código vetorizado) | Pequeno |
| 5 | Funções CEC2017 | Código oficial | Pacote `cec2017-py` (porte fiel) | Ver item 6 |
| 6 | Biblioteca descartada | — | O `opfunu` 1.0.1 **renumera** as funções (omite a F2, então a sua "F5" é a Schaffer F7) e **não aplica** o fator 5,12/100 do Rastrigin | Sem a troca, os resultados não seriam comparáveis |
| 7 | Número de execuções | Ambíguo (50 × 10) | 30 execuções independentes por função (com n = 30 a fórmula do Z reproduz a Tabela 13) | Desvios maiores que os publicados |

## Extensão proposta (FIS-3)
| Decisão | Justificativa |
|---|---|
| Acrescentar as entradas **Diversidade** e **Estagnação** | O FS3 só vê a iteração (é um cronograma). A lauda fuzzy exige ≥ 2 entradas (malha fechada) ou ≥ 3 (malha aberta). |
| Diversidade normalizada por $D_{ref}=\sqrt{\sum (ub-lb)^2/12}$ | Referência fixa: a mesma escala para qualquer inicialização. Com isso, a inicialização concentrada é detectada como diversidade baixa. |
| Termos da Diversidade assimétricos (B[0,0,0.25] M[0.05,0.3,0.55] A[0.35,1,1]) | Nos pilotos, a diversidade fica entre 0,2 e 0,45 durante quase toda a busca. |
| Estagnação = iterações sem melhora / 50 | 50 iterações ≈ 3% do orçamento. Não foi ajustado aos resultados. |
| **Média móvel de FQ amostras** no sensor de diversidade | O voo (a cada FQ = 3 iterações) faz a diversidade oscilar, e $c_1$ e $c_2$ "trepidavam". |
| Regras derivadas de princípios (base FS3 + correções por diversidade e estagnação) | Base completa (27 regras), monotônica e sem ajuste fino aos resultados, para evitar superajuste. |
