import itertools

import numpy as np

from fbsa.sistemas import TERMOS, fis_estendido

NIVEL = {"Baixa": 0, "Media": 1, "Alta": 2}


def test_base_completa_e_sem_conflitos():
    fis = fis_estendido()
    antecedentes = [tuple(a.values()) for a, _ in fis.regras]
    assert len(fis.regras) == 27
    assert set(antecedentes) == set(itertools.product(TERMOS, TERMOS, TERMOS))


def test_regras_monotonicas():
    """Mais sinais de 'preciso explorar' nunca diminuem c1 nem aumentam c2."""
    regra = {tuple(a.values()): c for a, c in fis_estendido().regras}
    for (it, dv, es), c in regra.items():
        if dv != "Baixa":                       # diversidade menor → c1 ≥, c2 ≤
            menor = TERMOS[NIVEL[dv] - 1]
            c_ = regra[(it, menor, es)]
            assert NIVEL[c_["c1"]] >= NIVEL[c["c1"]] and NIVEL[c_["c2"]] <= NIVEL[c["c2"]]
        if es != "Alta":                        # estagnação maior → c1 ≥
            maior = TERMOS[NIVEL[es] + 1]
            assert NIVEL[regra[(it, dv, maior)]["c1"]] >= NIVEL[c["c1"]]


def test_todas_as_entradas_influenciam():
    fis = fis_estendido()
    nomes = ["Iteracao", "Diversidade", "Estagnacao"]
    for v in nomes:
        outros = [o for o in nomes if o != v]
        efeito = max(
            abs(fis.avaliar(**{v: 1.0, outros[0]: a, outros[1]: b})["c1"]
                - fis.avaliar(**{v: 0.0, outros[0]: a, outros[1]: b})["c1"])
            for a in np.linspace(0, 1, 6) for b in np.linspace(0, 1, 6))
        assert efeito > 0.3, v


def test_casos_de_referencia():
    fis = fis_estendido()
    r = fis.avaliar(Iteracao=0.3, Diversidade=0.05, Estagnacao=1.0)   # convergência prematura
    assert r["c1"] > 2.1 and r["c2"] < 1.1
    r = fis.avaliar(Iteracao=1.0, Diversidade=1.0, Estagnacao=1.0)    # fim, enxame disperso
    assert r["c1"] < 1.0 and r["c2"] > 2.2
    r = fis.avaliar(Iteracao=0.5, Diversidade=0.3, Estagnacao=0.2)    # típica
    assert abs(r["c1"] - 1.6) < 0.01 and abs(r["c2"] - 1.6) < 0.01
