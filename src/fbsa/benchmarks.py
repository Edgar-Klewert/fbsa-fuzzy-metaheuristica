"""Funções de teste CEC2017 (numeração oficial, a mesma do artigo).
"""
from __future__ import annotations

import numpy as np


def funcao_cec2017(numero, dim):
    """Devolve (f, lb, ub, f_otimo) da função CEC2017 de número oficial `numero`.

    Usa o pacote `cec2017` (porte fiel do código C oficial, com os mesmos
    vetores de deslocamento e matrizes de rotação). A função avalia lotes:
    array (n, dim) → array (n,). O ótimo vale numero×100 (Tabela 4 do artigo).

    Observação: o pacote `opfunu` foi testado e descartado — ele renumera as
    funções (omite a F2) e não aplica o fator 5.12/100 do Rastrigin oficial.
    """
    import cec2017.functions as cf
    base = getattr(cf, f"f{numero}")

    def f(X):
        X = np.atleast_2d(X)
        return base(X)

    f.nome = (base.__doc__ or "").strip().splitlines()[0]
    return f, -100.0, 100.0, 100.0 * numero
