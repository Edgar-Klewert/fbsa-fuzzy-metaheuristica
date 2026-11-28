"""O motor Mamdani próprio deve coincidir com o scikit-fuzzy (mesmos termos e regras)."""
import numpy as np
import pytest

skfuzzy = pytest.importorskip("skfuzzy")
from skfuzzy import control as ctrl  # noqa: E402

from fbsa.sistemas import fis_estendido, fis_original  # noqa: E402


def _skfuzzy(fis):
    ants, cons = {}, {}
    for v in fis.entradas:
        a = ctrl.Antecedent(v.grid(501), v.nome)
        for t, p in v.termos.items():
            a[t] = skfuzzy.trimf(a.universe, p)
        ants[v.nome] = a
    for s in fis.saidas:
        c = ctrl.Consequent(s.grid(501), s.nome, defuzzify_method="centroid")
        for t, p in s.termos.items():
            c[t] = skfuzzy.trimf(c.universe, p)
        cons[s.nome] = c
    regras = []
    for ant, con in fis.regras:
        e = None
        for k, t in ant.items():
            e = ants[k][t] if e is None else e & ants[k][t]
        regras.append(ctrl.Rule(e, tuple(cons[s][con[s]] for s in con)))
    return ctrl.ControlSystemSimulation(ctrl.ControlSystem(regras))


@pytest.mark.parametrize("fis", [fis_original(3), fis_estendido()], ids=["FS3", "FIS-3"])
def test_mesma_saida_que_skfuzzy(fis):
    sim, rng = _skfuzzy(fis), np.random.default_rng(0)
    nomes = [v.nome for v in fis.entradas]
    for _ in range(150):
        x = {n: rng.random() for n in nomes}
        for k, v in x.items():
            sim.input[k] = v
        sim.compute()
        r = fis.avaliar(**x)
        assert abs(sim.output["c1"] - r["c1"]) < 5e-3
        assert abs(sim.output["c2"] - r["c2"]) < 5e-3
