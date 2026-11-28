"""Sistemas fuzzy do projeto.

* fis_original(k): FS1, FS2 e FS3 de Melin et al. (2022), com 1 entrada (iteração).
* fis_estendido(): extensão da equipe (FIS-3), com 3 entradas (iteração,
  diversidade, estagnação), 2 saídas (c1, c2) e 27 regras.
"""
from __future__ import annotations

import itertools

import numpy as np

from .fuzzy import MamdaniFIS, Variavel


# Funções de pertinência do artigo (Figs. 3–5), lidas dos gráficos:
#   iteração  em [0, 1]     : Baixa [0,0,0.42]  Média [0.08,0.5,0.92]  Alta [0.58,1,1]
#   c1 e c2   em [0.7, 2.5] : Baixa [0.7,0.7,1.45] Média [0.85,1.6,2.35] Alta [1.75,2.5,2.5]

TERMOS = ("Baixa", "Media", "Alta")
ITER = Variavel("Iteracao", (0.0, 1.0),
                {"Baixa": [0.0, 0.0, 0.42], "Media": [0.08, 0.5, 0.92], "Alta": [0.58, 1.0, 1.0]},
                "fração das iterações")
C_TERMOS = {"Baixa": [0.7, 0.7, 1.45], "Media": [0.85, 1.6, 2.35], "Alta": [1.75, 2.5, 2.5]}
C1 = Variavel("c1", (0.7, 2.5), dict(C_TERMOS), "coef. cognitivo")
C2 = Variavel("c2", (0.7, 2.5), dict(C_TERMOS), "coef. social")


def fis_original(k: int) -> MamdaniFIS:
    """FS1 (c1↑ c2↑), FS2 (c1↑ c2↓), FS3 (c1↓ c2↑) — Figs. 6–8 do artigo."""
    sobe = {"Baixa": "Baixa", "Media": "Media", "Alta": "Alta"}
    desce = {"Baixa": "Alta", "Media": "Media", "Alta": "Baixa"}
    m1, m2 = {1: (sobe, sobe), 2: (sobe, desce), 3: (desce, sobe)}[k]
    regras = [({"Iteracao": t}, {"c1": m1[t], "c2": m2[t]}) for t in TERMOS]
    return MamdaniFIS([ITER], [C1, C2], regras, nome=f"FS{k} (artigo)")


# Extensão: duas novas entradas medidas a cada iteração da busca.
DIV = Variavel("Diversidade", (0.0, 1.0),
               {"Baixa": [0.0, 0.0, 0.25], "Media": [0.05, 0.3, 0.55], "Alta": [0.35, 1.0, 1.0]},
               "dispersão relativa à inicial")
EST = Variavel("Estagnacao", (0.0, 1.0),
               {"Baixa": [0.0, 0.0, 0.4], "Media": [0.1, 0.5, 0.9], "Alta": [0.6, 1.0, 1.0]},
               "iterações sem melhora / janela")

_NIVEL = {"Baixa": 0, "Media": 1, "Alta": 2}
_TERMO = {0: "Baixa", 1: "Media", 2: "Alta"}


def consequentes_estendido(it, dv, es):
    """Conhecimento especialista codificado (ver notebook, seção 4).

    Ponto de partida = FS3 (melhor sistema do artigo): c1 cai e c2 sobe ao
    longo das iterações (exploração → explotação).
      * Diversidade Baixa  → risco de convergência prematura: +1 nível em c1
                             e −1 nível em c2 (mais exploração individual).
      * Diversidade Alta   → enxame ainda espalhado: −1 em c1 e +1 em c2
                             (puxa as aves para o melhor global).
      * Estagnação Alta    → busca travada: +1 em c1 para diversificar, mas
                             só antes da fase final (Iteração Alta), para não
                             desmontar a convergência nas últimas iterações.
    Os níveis são saturados em [Baixa, Alta].
    """
    base = 2 - _NIVEL[it]                         # Baixa→2, Media→1, Alta→0
    a_div = {"Baixa": +1, "Media": 0, "Alta": -1}[dv]
    a_est = 1 if (es == "Alta" and it != "Alta") else 0
    n1 = int(np.clip(base + a_div + a_est, 0, 2))
    n2 = int(np.clip((2 - base) - a_div, 0, 2))
    return _TERMO[n1], _TERMO[n2]


def fis_estendido() -> MamdaniFIS:
    regras = []
    for it, dv, es in itertools.product(TERMOS, TERMOS, TERMOS):
        c1, c2 = consequentes_estendido(it, dv, es)
        regras.append(({"Iteracao": it, "Diversidade": dv, "Estagnacao": es}, {"c1": c1, "c2": c2}))
    return MamdaniFIS([ITER, DIV, EST], [C1, C2], regras, nome="FIS-3 (extensão)")
