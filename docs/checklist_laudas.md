# Checklist dos requisitos

## Lauda — Projeto Fuzzy (malha fechada)
| Requisito | Onde |
|---|---|
| Cenário de controle resolvível com fuzzy | Notebook §1, §1.4 |
| ≥ 2 entradas e ≥ 1 saída com domínios e pertinências | Notebook §3 (3 entradas, 2 saídas) · `src/fbsa/sistemas.py` |
| Base de regras com cobertura e coerência; Mamdani/TS justificado | Notebook §2, §4 · `tests/test_sistemas_estendido.py` |
| Modelo de resposta do ambiente ("física") | Notebook §1.4, §8 · `src/fbsa/bsa.py` |
| Realimentação | `bsa()`: o estado medido em t alimenta o controlador em t+1 |
| Simulação visual em tempo real | `scripts/simulacao_tempo_real.py` · Notebook §10 |
| Duas condições iniciais ou perturbação | Notebook §9.2 (duas condições) e §9.3 (perturbação) |
| Vídeo de 1–2 min | **A gravar** (`python scripts/simulacao_tempo_real.py --perturbar 150`) |
| Estrutura: introdução, variáveis, regras, testes, superfícies, conclusões | Notebook §1–§11 |
| ≥ 4 testes (típico, extremos, transição) *(item da malha aberta, incluído)* | Notebook §6 (7 testes) |
| Superfícies duas a duas *(item da malha aberta, incluído)* | Notebook §7 · `outputs/figuras/` |
| Declaração de IA | **A preencher pela equipe** (início do notebook) |
| Bônus: tempo real | `scripts/simulacao_tempo_real.py` |
| Bônus: funcionamento interno (pertinências, regras, agregação, defuzzificação) | Notebook §6.1 · painéis 5–8 da simulação |

## Lauda — Metaheurísticas (integração com fuzzy)
| Requisito | Onde / status |
|---|---|
| Artigo revisado por pares, ≤ 5 anos, metaheurística central | Soft Computing (2022) · `docs/artigo_referencia.md` |
| Fuzzy integrado à metaheurística | FBSA (artigo) + FIS-3 (extensão, extensão exploratória; confirmar com a professora) |
| Material comparando artigo × replicação | `docs/decisoes_e_adaptacoes.md` · `docs/replicacao_e_divergencias.md` |
| Teste piloto | `scripts/rodar_piloto.py` · Notebook §9.4 |
| Replicação completa (10 funções, 30 execuções, teste Z) | `scripts/replicacao_completa.py` · Notebook §9.5 |
| Resultados lado a lado com o artigo + proximidade e divergência | `outputs/comparacao_artigo.md` · `docs/replicacao_e_divergencias.md` · Notebook §9.5 |
| Declaração de IA no notebook | **A preencher pela equipe** |
| Bônus do veículo (Scopus ≥ P50) | Tirar o print da página do Scopus da *Soft Computing* |
