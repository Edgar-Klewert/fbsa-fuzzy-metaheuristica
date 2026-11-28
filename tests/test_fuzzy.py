import numpy as np
import pytest

from fbsa.fuzzy import MamdaniFIS, Variavel, trimf


def test_trimf_triangulo_basico():
    x = np.array([0.0, 0.25, 0.5, 0.75, 1.0])
    assert np.allclose(trimf(x, [0, 0.5, 1]), [0, 0.5, 1, 0.5, 0])


def test_trimf_ombros():
    x = np.array([0.0, 0.5, 1.0])
    assert np.allclose(trimf(x, [0, 0, 1]), [1, 0.5, 0])   # ombro esquerdo
    assert np.allclose(trimf(x, [0, 1, 1]), [0, 0.5, 1])   # ombro direito


def test_fuzzificar_satura_fora_do_universo():
    v = Variavel("x", (0, 1), {"B": [0, 0, 1], "A": [0, 1, 1]})
    assert v.fuzzificar(-5) == {"B": 1.0, "A": 0.0}
    assert v.fuzzificar(9) == {"B": 0.0, "A": 1.0}


def _fis_simples():
    e = Variavel("e", (0, 1), {"B": [0, 0, 1], "A": [0, 1, 1]})
    s = Variavel("s", (0, 10), {"B": [0, 0, 5], "A": [5, 10, 10]})
    return MamdaniFIS([e], [s], [({"e": "B"}, {"s": "B"}), ({"e": "A"}, {"s": "A"})])


def test_mamdani_regra_unica_ativa_da_centroide_do_conjunto():
    # só "B" ativo: centroide do triângulo [0, 0, 5] = 5/3
    assert _fis_simples().avaliar(e=0.0)["s"] == pytest.approx(5 / 3, abs=0.02)


def test_mamdani_simetria():
    assert _fis_simples().avaliar(e=0.5)["s"] == pytest.approx(5.0, abs=1e-6)


def test_mamdani_detalhes_expoe_valores_internos():
    r, d = _fis_simples().avaliar(detalhes=True, e=0.3)
    assert set(d) == {"pertinencias", "ativacoes", "saidas"}
    assert np.allclose(d["ativacoes"], [0.7, 0.3])
    agreg = d["saidas"]["s"]["agregado"]
    assert agreg.max() == pytest.approx(0.7, abs=1e-9)
