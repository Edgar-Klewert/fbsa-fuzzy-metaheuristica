
import numpy as np
import pytest

from fbsa.sistemas import fis_original



@pytest.mark.parametrize("k,esperado", [(1, ("Baixa", "Alta")), (2, ("Baixa", "Baixa")), (3, ("Alta", "Alta"))])
def test_fs_original_regra_inicio(k, esperado):
    # (c1 no início, c2 no fim) conforme Figs. 6–8 do artigo
    regras = fis_original(k).regras
    assert regras[0][1]["c1"] == esperado[0]
    assert regras[2][1]["c2"] == esperado[1]


def test_fs3_c1_decresce_c2_cresce():
    fis = fis_original(3)
    y = [fis.avaliar(Iteracao=t) for t in np.linspace(0, 1, 21)]
    c1, c2 = [r["c1"] for r in y], [r["c2"] for r in y]
    assert all(a >= b - 1e-9 for a, b in zip(c1, c1[1:]))
    assert all(a <= b + 1e-9 for a, b in zip(c2, c2[1:]))
