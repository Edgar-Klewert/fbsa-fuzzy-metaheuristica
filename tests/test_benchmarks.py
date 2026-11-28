import numpy as np
import pytest

from fbsa.benchmarks import funcao_cec2017


@pytest.mark.parametrize("k,nome", [(5, "Rastrigin"), (6, "Schaffer"), (7, "Lunacek"),
                                    (8, "Non-Continuous Rastrigin"), (9, "Levy"), (10, "Schwefel"),
                                    (11, "Hybrid Function 1"), (21, "Composition Function 1"),
                                    (22, "Composition Function 2"), (23, "Composition Function 3")])
def test_numeracao_oficial(k, nome):
    f, *_ = funcao_cec2017(k, 30)
    assert nome in f.nome


@pytest.mark.parametrize("k", [5, 6, 7, 8, 11])
def test_valor_no_otimo(k):
    from cec2017 import transforms
    f, lb, ub, fo = funcao_cec2017(k, 30)
    assert fo == 100 * k
    assert f(transforms.shifts[k - 1][:30][None, :])[0] == pytest.approx(fo, abs=1e-6)


def test_avalia_lote():
    f, lb, ub, _ = funcao_cec2017(5, 10)
    X = np.random.default_rng(0).uniform(lb, ub, (7, 10))
    assert f(X).shape == (7,)
