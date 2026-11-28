"""Sistemas fuzzy do projeto.

* fis_original(k): FS1, FS2 e FS3 de Melin et al. (2022), com 1 entrada (iteração).
"""
from __future__ import annotations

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
