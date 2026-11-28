import numpy as np

from fbsa.bsa import bsa, diversidade
from fbsa.controladores import ControladorFixo, ControladorFuzzy
from fbsa.sistemas import fis_estendido


def esfera(X):
    return np.sum(np.atleast_2d(X) ** 2, axis=1)


def test_diversidade_zero_para_enxame_colapsado():
    assert diversidade(np.ones((5, 3))) == 0.0


def test_reprodutivel_com_semente():
    a = bsa(esfera, 5, -10, 10, ControladorFixo(), M=60, seed=3)[1]
    b = bsa(esfera, 5, -10, 10, ControladorFixo(), M=60, seed=3)[1]
    assert a == b


def test_melhor_nunca_piora_e_converge():
    _, gf, h = bsa(esfera, 5, -10, 10, ControladorFuzzy(fis_estendido()), M=200, seed=0)
    assert np.all(np.diff(h["best"]) <= 1e-12)
    assert gf < 1e-3


def test_estado_enviado_ao_controlador_esta_normalizado():
    estados = []

    class Espiao(ControladorFixo):
        def __call__(self, estado):
            estados.append(estado)
            return super().__call__(estado)

    bsa(esfera, 4, -5, 5, Espiao(), M=80, seed=1)
    for e in estados:
        assert all(0.0 <= e[k] <= 1.0 for k in ("Iteracao", "Diversidade", "Estagnacao"))
    assert estados[0]["Iteracao"] == 0.0 and estados[-1]["Iteracao"] == 1.0


def test_perturbacao_aumenta_diversidade():
    _, _, h = bsa(esfera, 10, -10, 10, ControladorFixo(), M=120, seed=2, perturbacao=(100, 0.5))
    assert h["div"][101:104].max() > h["div"][95:100].mean()
