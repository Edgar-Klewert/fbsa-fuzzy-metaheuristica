# Replicação do estudo de caso 2 (CEC2017) e análise de divergências

**Protocolo (Tabela 3 do artigo):** 1500 iterações, população 30, D = 30, FQ = 3, a₁ = a₂ = 1, domínio [−100, 100]³⁰.
**Execuções:** 30 independentes por função e algoritmo (sementes 0–29). Com n = 30 a fórmula do teste Z reproduz os Z da Tabela 13.
**Teste:** Z unilateral, α = 0,05, Z_c = −1,64 (H₁: média FBSA < média BSA).
**Reprodução:** `python scripts/replicacao_completa.py` (≈ 4 min em 2 núcleos) e `python scripts/analisar_replicacao.py`.

## Resultados lado a lado
Médias de 30 execuções (desvio-padrão amostral na tabela completa em `outputs/comparacao_artigo.md`). "Ev." = evidência (S/NS).

| F | BSA rep. | BSA artigo | Δ BSA | FBSA-FS3 rep. | FBSA artigo | Δ FBSA | Z rep. | Ev. rep. | Z artigo | Ev. art. |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 677,9 | 839,6 | −19,3% | 714,8 | 712,7 | +0,3% | +4,21 | NS | −80,83 | S |
| 6 | 646,2 | 673,2 | −4,0% | 631,9 | 641,4 | −1,5% | −4,56 | **S** | −100,75 | S |
| 7 | 997,9 | 1355,0 | −26,4% | 990,6 | 1044,4 | −5,2% | −0,72 | NS | −140,57 | S |
| 8 | 951,9 | 1075,0 | −11,5% | 987,3 | 986,3 | +0,1% | +4,29 | NS | −67,10 | S |
| 9 | 3561,0 | 7601,7 | −53,2% | 2038,5 | 3300,7 | −38,2% | −5,04 | **S** | −97,40 | S |
| 10 | 5944,6 | 7243,0 | −17,9% | 7782,3 | 7240,2 | +7,5% | +6,87 | NS | −0,11 | NS |
| 11 | 1375,3 | 5348,6 | −74,3% | 1382,9 | 1702,3 | −18,8% | +0,55 | NS | −47,70 | S |
| 21 | 2457,5 | 2644,5 | −7,1% | 2477,7 | 2486,4 | −0,3% | +1,36 | NS | −90,37 | S |
| 22 | 4567,6 | 8183,9 | −44,2% | 3988,2 | 3922,2 | +1,7% | −0,85 | NS | −83,77 | S |
| 23 | 2872,3 | 3352,2 | −14,3% | 2833,6 | 2980,7 | −4,9% | −2,71 | **S** | −107,54 | S |

(Δ = (replicação − artigo) / artigo. Valores negativos significam que a nossa média é menor, isto é, melhor.)

**Resumo**
- Evidência significativa a favor do FBSA: **3 de 10 funções** na replicação (F6, F9, F23) contra **9 de 10** no artigo.
- Mesma conclusão estatística (S/S ou NS/NS) em **4 de 10** funções (F6, F9, F10, F23).
- O FBSA-FS3 tem média menor que o BSA em **5 de 10** funções (artigo: 9 de 10; na F10 as médias publicadas são praticamente iguais).
- A extensão FIS-3 é significativamente melhor que o BSA em 2 de 10 funções (F6 e F9) e é pior que o FS3 na maioria. Ela é uma proposta exploratória da equipe e **não** faz parte do artigo.

## Proximidade com o artigo
1. **O FBSA replicado ficou próximo do publicado.** A diferença é de até 5% em 6 funções (F5, F6, F8, F21, F22 e F23) e de até 8% em 8 funções (com F7 e F10). Esses números são notáveis, porque as funções de pertinência foram lidas de gráficos e os parâmetros P e FL não são informados.
2. **O FBSA ficou melhor que o publicado nas funções F9 (−38%) e F11 (−19%).**
3. **A ordem de grandeza de todas as funções foi reproduzida**, o que confirma que o benchmark (numeração, deslocamentos e rotações da CEC2017) e o BSA estão corretos. O ótimo conhecido de cada função foi conferido no notebook (seção 8).

## Divergências e hipóteses
| # | Divergência observada | Hipótese | Como verificar |
|---|---|---|---|
| 1 | **O BSA de referência da replicação é melhor que o publicado em todas as 10 funções** (de −4% na F6 a −74% na F11). Por isso o ganho do fuzzy encolhe ou some. | O BSA do artigo pode ter sido executado com uma implementação mais fraca (P, FL e regra de seleção de produtores diferentes, ou parâmetros de Meng aplicados de outra forma). O texto não informa P nem FL. | Rodar o BSA original de Meng (código oficial em MATLAB) com a mesma semente e orçamento. |
| 2 | **Os desvios-padrão publicados são muito menores** (F5: 4,3 e 7,4 contra 37,5 e 30,0 na replicação), e por isso os Z do artigo chegam a −140. | Os desvios do artigo não parecem ser entre execuções independentes. O texto cita "50 execuções" e "10 experimentos por função", o que sugere desvio entre médias de blocos. Com desvios de execuções individuais, o Z cai uma ordem de grandeza. | Ler o texto e as tabelas intermediárias (Tabela 6 × 13: médias diferentes para o mesmo FBSA, F5: 716,0 × 712,74). |
| 3 | **F10 (Schwefel): o FBSA é significativamente pior** (+30,9% de erro; Z = +6,87). O artigo trata essa função como empate (Z = −0,11). | A F10 tem muitos ótimos locais distantes. Com c₁ baixo e c₂ alto, o FS3 reduz a memória individual e aumenta a atração pelo melhor global, o que favorece convergência prematura. O BSA fixo conserva c₁ = 1,5. | Registrar a diversidade final em F10 (já exposta pelo histórico `hist["div"]`). |
| 4 | **F5, F8 e F21: o FBSA não vence o BSA** (Z positivo ou próximo de zero), embora o FBSA reproduza o valor publicado. | Mesma causa da divergência 1: o BSA publicado é pior do que o nosso. No artigo, a melhora nessas três funções é de 15%, 8% e 6%, bem menor que nas funções F9, F11 e F22 (entre 52% e 68%). | Idem 1. |
| 5 | **A F9 (Levy) e a F22 (Composição 2) têm desvios enormes na replicação** (1421 e 2368 no BSA). | Nessas paisagens a qualidade final depende de a população cair ou não na bacia certa, então a média depende de poucas execuções boas. | Aumentar o número de execuções ou comparar medianas. |
| 6 | **Orçamento menor que o oficial:** 30 × 1500 = 45 mil avaliações, contra 300 mil do protocolo da CEC2017 (10 000 × D). | O próprio artigo usa o orçamento reduzido (Tabela 3). Mantivemos o mesmo, para a comparação ser justa. | — |

## Conclusão da análise
A replicação **confirma o mecanismo**, isto é, o FBSA reproduz os valores publicados para o FBSA em ordem de grandeza e, em 6 das 10 funções, dentro de 5%. A replicação **não confirma a magnitude do ganho sobre o BSA**: em 7 das 10 funções não há evidência estatística de melhora, e na F10 o FBSA é pior. A causa mais provável é que o BSA de referência do artigo é menos eficiente do que o nosso (divergência 1), somada a um desvio-padrão que não parece vir de execuções independentes (divergência 2). Tomamos isso como resultado, sem ajustar parâmetros para aproximar os números do artigo.
