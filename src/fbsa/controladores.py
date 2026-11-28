"""Controladores: recebem o estado da busca e devolvem (c1, c2).
"""
from __future__ import annotations

from .fuzzy import MamdaniFIS


class ControladorFixo:
    nome = "BSA (c1=c2=1.5)"
    def __init__(self, c1=1.5, c2=1.5):
        self.c = (c1, c2)
    def __call__(self, estado):
        return self.c


class ControladorFuzzy:
    def __init__(self, fis: MamdaniFIS):
        self.fis, self.nome = fis, fis.nome
        self.entradas = [v.nome for v in fis.entradas]
    def __call__(self, estado):
        r = self.fis.avaliar(**{k: estado[k] for k in self.entradas})
        return r["c1"], r["c2"]
