"""Funções de teste CEC2017 (via opfunu)."""
from __future__ import annotations

import warnings

import numpy as np


def funcao_cec2017(numero, dim):
    """Devolve (f, lb, ub, f_otimo) da função CEC2017 `numero` usando o opfunu.

    A função avalia lotes: array (n, dim) → array (n,).
    """
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        from opfunu.cec_based import cec2017
    prob = getattr(cec2017, f"F{numero}2017")(ndim=dim)

    def f(X):
        X = np.atleast_2d(X)
        return np.array([prob.evaluate(x) for x in X])

    f.nome = prob.name.split(":", 1)[1].strip()
    return f, float(prob.lb[0]), float(prob.ub[0]), prob.f_global
