import numpy as np

from fbsa.bsa import bsa
from fbsa.controladores import ControladorFuzzy
from fbsa.sistemas import fis_estendido


def esfera(X):
    return np.sum(np.atleast_2d(X) ** 2, axis=1)


def test_filtro_reduz_trepidacao_da_acao_de_controle():
    ctl = ControladorFuzzy(fis_estendido())
    _, _, cru = bsa(esfera, 10, -100, 100, ctl, M=300, seed=4, janela_div=1)
    _, _, filt = bsa(esfera, 10, -100, 100, ctl, M=300, seed=4)
    tv = lambda s: np.abs(np.diff(s)).sum()          # variação total
    assert tv(filt["c2"]) < tv(cru["c2"])
