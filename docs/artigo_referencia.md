# Artigo de referência

MELIN, P.; MIRAMONTES, I.; CARVAJAL, O.; PRADO-ARECHIGA, G. **Fuzzy dynamic parameter adaptation in the bird swarm algorithm for neural network optimization.** *Soft Computing*, 26(18), 9497–9514, 2022.
DOI: [10.1007/s00500-021-06729-7](https://doi.org/10.1007/s00500-021-06729-7) · Texto aberto: [PMC8744577](https://pmc.ncbi.nlm.nih.gov/articles/PMC8744577/)

## Resumo
O artigo propõe o **Fuzzy Bird Swarm Algorithm (FBSA)**: um sistema fuzzy Mamdani ajusta, a cada iteração, os coeficientes cognitivo ($c_1$) e social ($c_2$) do Bird Swarm Algorithm (Meng et al., 2016). Três bases de regras (FS1, FS2, FS3), com funções triangulares e gaussianas, são comparadas em três estudos de caso: 10 funções clássicas, 10 funções do CEC2017 e a otimização da arquitetura de uma rede neural para risco de hipertensão.

## Recorte escolhido para a replicação
**Estudo de caso 2 — CEC2017** (Tabelas 3, 4, 6 e 13). O estudo de caso 3 depende de dados clínicos não disponíveis.

| Parâmetro (Tabela 3) | BSA | FBSA |
|---|---|---|
| Iterações $M$ | 1500 | 1500 |
| População | 30 | 30 |
| Dimensão | 30 | 30 |
| $FQ$ | 3 | 3 |
| $c_1$, $c_2$ | 1,5 / 1,5 | dinâmicos (fuzzy) |
| $a_1$, $a_2$ | 1 / 1 | 1 / 1 |

**Funções (Tabela 4):** F5 Rastrigin, F6 Expanded Schaffer F6, F7 Lunacek Bi-Rastrigin, F8 Non-Continuous Rastrigin, F9 Levy, F10 Schwefel, F11 Hybrid 1, F21–F23 Composition 1–3. Domínio $[-100, 100]^{30}$.

## Sistema fuzzy original
- **Entrada:** Iteração $= t/M \in [0,1]$ (Eq. 8), termos Baixa/Média/Alta (Fig. 3).
- **Saídas:** $c_1$ e $c_2 \in [0{,}7;\ 2{,}5]$, termos Baixa/Média/Alta (Figs. 4–5).
- **Regras (Figs. 6–8):** FS1 ($c_1$↑ $c_2$↑), FS2 ($c_1$↑ $c_2$↓), FS3 ($c_1$↓ $c_2$↑). O **FS3 com triangulares** foi o melhor no CEC2017.

Os valores numéricos das funções de pertinência **não estão no texto**. Eles foram lidos dos gráficos (ver [decisões](decisoes_e_adaptacoes.md)).

## Resultados publicados (Tabela 13, média ± desvio padrão)
| F | BSA | FBSA | Z | Evidência |
|---|---|---|---|---|
| 5 | 839,55 ± 4,30 | 712,74 ± 7,44 | −80,83 | S |
| 6 | 673,23 ± 1,19 | 641,39 ± 1,26 | −100,75 | S |
| 7 | 1354,97 ± 8,70 | 1044,43 ± 8,41 | −140,57 | S |
| 8 | 1075,02 ± 6,52 | 986,26 ± 3,16 | −67,10 | S |
| 9 | 7601,72 ± 217,87 | 3300,65 ± 105,02 | −97,40 | S |
| 10 | 7242,97 ± 78,28 | 7240,19 ± 119,18 | −0,11 | NS |
| 11 | 5348,57 ± 335,48 | 1702,34 ± 250,48 | −47,70 | S |
| 21 | 2644,52 ± 8,46 | 2486,35 ± 4,51 | −90,37 | S |
| 22 | 8183,92 ± 96,92 | 3922,18 ± 261,25 | −83,77 | S |
| 23 | 3352,21 ± 13,05 | 2980,71 ± 13,70 | −107,54 | S |

Teste Z unilateral, α = 0,05, $Z_c = -1{,}64$; H₀: μ_FBSA ≥ μ_BSA.

## Inconsistências e ambiguidades observadas
1. A Tabela 6 e a Tabela 13 trazem médias diferentes para o "mesmo" FBSA (F5: 716,0 × 712,74).
2. O texto fala em "50 execuções independentes" e em "10 experimentos por função". Os desvios pequenos sugerem que o desvio é calculado entre médias de blocos.
3. As funções F5–F10 aparecem rotuladas como "unimodais", mas são multimodais.
4. Os parâmetros $P$ e $FL$ do BSA não são informados.
5. O orçamento de 45 mil avaliações (30 × 1500) é menor que as 300 mil do protocolo oficial do CEC2017.
