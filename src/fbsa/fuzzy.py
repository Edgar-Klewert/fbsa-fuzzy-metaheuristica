"""Motor de inferência Mamdani (mín / máx / centroide) com funções triangulares.

O motor devolve, além da saída crisp, todos os valores internos (pertinências,
força de disparo das regras, conjuntos implicados e agregação), usados nas
visualizações do funcionamento interno do sistema fuzzy.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np


def trimf(x, abc):
    """Triangular [a, b, c]; aceita ombros (a == b ou b == c)."""
    a, b, c = abc
    x = np.asarray(x, dtype=float)
    y = np.zeros_like(x)
    if b > a:
        m = (x >= a) & (x <= b)
        y[m] = (x[m] - a) / (b - a)
    if c > b:
        m = (x >= b) & (x <= c)
        y[m] = np.maximum(y[m], (c - x[m]) / (c - b))
    y[x == b] = 1.0
    return np.clip(y, 0.0, 1.0)


# ---------------------------------------------------------------------------
# 2. Motor Mamdani
# ---------------------------------------------------------------------------

@dataclass
class Variavel:
    nome: str
    universo: tuple            # (min, max)
    termos: dict               # {"Baixa": [a,b,c], ...}
    unidade: str = ""

    def grid(self, n=501):
        return np.linspace(self.universo[0], self.universo[1], n)

    def fuzzificar(self, x):
        x = float(np.clip(x, *self.universo))
        return {t: float(trimf(np.array([x]), p)[0]) for t, p in self.termos.items()}


@dataclass
class MamdaniFIS:
    """Mamdani: E = min, implicação = min, agregação = max, defuzz = centroide."""
    entradas: list
    saidas: list
    regras: list               # [({"Iteracao":"Baixa",...}, {"c1":"Alta","c2":"Baixa"}), ...]
    nome: str = "FIS"
    n_pontos: int = 501
    _cache: dict = field(default_factory=dict, repr=False)

    def __post_init__(self):
        for s in self.saidas:
            u = s.grid(self.n_pontos)
            self._cache[s.nome] = (u, {t: trimf(u, p) for t, p in s.termos.items()})

    def avaliar(self, detalhes=False, **x):
        mu = {v.nome: v.fuzzificar(x[v.nome]) for v in self.entradas}
        ativ = np.array([min(mu[v][t] for v, t in ant.items()) for ant, _ in self.regras])
        res, interno = {}, {}
        for s in self.saidas:
            u, mfs = self._cache[s.nome]
            implicados = [np.minimum(w, mfs[cons[s.nome]]) for w, (_, cons) in zip(ativ, self.regras)]
            agreg = np.max(implicados, axis=0)
            area = agreg.sum()
            y = float((u * agreg).sum() / area) if area > 0 else float(np.mean(s.universo))
            res[s.nome] = y
            if detalhes:
                interno[s.nome] = dict(universo=u, implicados=implicados, agregado=agreg)
        if detalhes:
            return res, dict(pertinencias=mu, ativacoes=ativ, saidas=interno)
        return res

    def tabela_regras(self):
        linhas = []
        for i, (ant, cons) in enumerate(self.regras, 1):
            linhas.append({"#": i, **ant, **cons})
        return linhas
