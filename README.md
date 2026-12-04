# FBSA — Bird Swarm Algorithm com adaptação fuzzy de parâmetros

Projeto integrado de **Lógica Fuzzy** e **Metaheurísticas**, Inteligência Computacional (Profa. Polyana Santos Fonseca Nascimento).

**Integrantes:** Edgar Klewert da Costa Araújo · Adler Augustus de Castro Mota

Um controlador fuzzy **Mamdani** ajusta, a cada iteração, os coeficientes cognitivo ($c_1$) e social ($c_2$) do **Bird Swarm Algorithm (BSA)**, em **malha fechada**: o controlador mede o estado do enxame (fase da busca, diversidade e estagnação), decide $c_1$ e $c_2$, e o enxame se move segundo as equações do BSA. O novo estado é medido e realimenta o controlador.

**Artigo de referência:** Melin, P.; Miramontes, I.; Carvajal, O.; Prado-Arechiga, G. *Fuzzy dynamic parameter adaptation in the bird swarm algorithm for neural network optimization.* **Soft Computing** 26, 9497–9514 (2022). [DOI](https://doi.org/10.1007/s00500-021-06729-7) · [texto aberto](https://pmc.ncbi.nlm.nih.gov/articles/PMC8744577/)

![Simulação em tempo real](outputs/sim_tempo_real.gif)

---

## Parte teórica (resumo)

| | Artigo (FS3) | Extensão da equipe (FIS-3) |
|---|---|---|
| Tipo | Mamdani | Mamdani (mín / mín / máx / centroide) |
| Entradas | Iteração | Iteração, **Diversidade**, **Estagnação** |
| Saídas | $c_1$, $c_2 \in [0{,}7;\ 2{,}5]$ | as mesmas |
| Regras | 3 | 27 (base completa) |
| Comportamento | cronograma fixo: $c_1$↓ $c_2$↑ | cronograma do FS3 **corrigido pelo estado medido** |

**Princípios da base de regras:** diversidade baixa → mais exploração ($c_1$↑, $c_2$↓); diversidade alta → mais explotação ($c_1$↓, $c_2$↑); estagnação alta fora da fase final → $c_1$↑. Detalhes, testes e superfícies estão no [notebook](notebooks/Projeto_Fuzzy_FBSA.ipynb). As decisões e adaptações estão em [docs/decisoes_e_adaptacoes.md](docs/decisoes_e_adaptacoes.md).

## Parte técnica

### Estrutura
```
.
├── src/fbsa/
│   ├── fuzzy.py            # motor Mamdani próprio (expõe valores internos)
│   ├── sistemas.py         # FS1–FS3 do artigo e FIS-3 (27 regras)
│   ├── controladores.py    # controlador fixo e controlador fuzzy
│   ├── bsa.py              # BSA em malha fechada (sensores, filtro, perturbação)
│   └── benchmarks.py       # CEC2017 com numeração oficial
├── notebooks/
│   └── Projeto_Fuzzy_FBSA.ipynb   # entrega fuzzy (executado, com saídas)
├── scripts/
│   ├── simulacao_tempo_real.py    # animação ao vivo (bônus)
│   ├── rodar_piloto.py            # piloto rápido em funções CEC2017
│   ├── replicacao_completa.py     # replicação do artigo: 10 funções × 30 execuções
│   ├── analisar_replicacao.py     # tabela lado a lado, teste Z e figuras
│   └── gerar_figuras.py           # pertinências e superfícies em PNG
├── tests/                  # pytest: motor, regras, equivalência com scikit-fuzzy, BSA, benchmarks
├── docs/                   # artigo de referência, decisões, checklist das laudas
├── outputs/                # GIF, figuras e resultados (.csv)
├── conftest.py · pytest.ini · requirements.txt
```

### Instalação
```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Execução
| O quê | Comando (na raiz) |
|---|---|
| Testes | `pytest` |
| Notebook | `jupyter notebook notebooks/Projeto_Fuzzy_FBSA.ipynb` |
| Simulação ao vivo | `python scripts/simulacao_tempo_real.py --perturbar 150` |
| Simulação em D=30 | `python scripts/simulacao_tempo_real.py --funcao 9 --dim 30 --iter 600` |
| Gravar GIF | `python scripts/simulacao_tempo_real.py --perturbar 60 --iter 120 --salvar outputs/sim_tempo_real.gif` |
| Piloto rápido | `python scripts/rodar_piloto.py --funcoes 5 9 22 --execucoes 10` |
| Replicação completa (≈ 4 min) | `python scripts/replicacao_completa.py` |
| Comparação com o artigo | `python scripts/analisar_replicacao.py` |
| Figuras estáticas | `python scripts/gerar_figuras.py` |

### Replicação do artigo (CEC2017, D=30, 30 execuções, teste Z)
Protocolo da Tabela 3 do artigo: 1500 iterações, população 30, FQ = 3. Médias de 30 execuções; teste Z unilateral com α = 0,05 (Z_c = −1,64). Tabela completa em [outputs/comparacao_artigo.md](outputs/comparacao_artigo.md) e análise em [docs/replicacao_e_divergencias.md](docs/replicacao_e_divergencias.md).

| F | BSA (rep.) | BSA (artigo) | FBSA-FS3 (rep.) | FBSA (artigo) | Z (rep.) | Evidência rep. / artigo |
|---|---|---|---|---|---|---|
| 5 | 677,9 | 839,6 | 714,8 | 712,7 | +4,21 | NS / S |
| 6 | 646,2 | 673,2 | 631,9 | 641,4 | −4,56 | S / S |
| 7 | 997,9 | 1355,0 | 990,6 | 1044,4 | −0,72 | NS / S |
| 8 | 951,9 | 1075,0 | 987,3 | 986,3 | +4,29 | NS / S |
| 9 | 3561,0 | 7601,7 | 2038,5 | 3300,7 | −5,04 | S / S |
| 10 | 5944,6 | 7243,0 | 7782,3 | 7240,2 | +6,87 | NS / NS |
| 11 | 1375,3 | 5348,6 | 1382,9 | 1702,3 | +0,55 | NS / S |
| 21 | 2457,5 | 2644,5 | 2477,7 | 2486,4 | +1,36 | NS / S |
| 22 | 4567,6 | 8183,9 | 3988,2 | 3922,2 | −0,85 | NS / S |
| 23 | 2872,3 | 3352,2 | 2833,6 | 2980,7 | −2,71 | S / S |

- **Proximidade:** o FBSA-FS3 replicado fica a menos de 5% do valor publicado em 6 das 10 funções.
- **Divergência principal:** o BSA de referência da replicação é melhor que o publicado nas 10 funções. Por isso há evidência significativa a favor do FBSA em 3 de 10 funções (artigo: 9 de 10).
- **F10 (Schwefel):** o FBSA é pior que o BSA na replicação; no artigo é empate.
- **Extensão FIS-3:** significativa em 2 de 10 funções e sem superar o FS3 de forma consistente.
- Nenhum parâmetro foi ajustado para aproximar os números do artigo.

### Status
- [x] Entrega de Lógica Fuzzy (notebook, simulação em tempo real, testes)
- [x] Replicação completa: 10 funções × 30 execuções + teste Z
- [x] Análise de proximidade e divergência com o artigo
- [x] Slides de apoio à defesa oral

### Limitações conhecidas
- As funções de pertinência do artigo foram lidas dos gráficos.
- Os desvios-padrão publicados parecem não ser entre execuções independentes, o que impede comparar os Z diretamente.
- $P$, $FL$ e a divisão produtores/*scroungers* do BSA não são informados no artigo.
- O centroide limita a faixa efetiva de $c_1$ e $c_2$ a ≈0,95–2,25.
