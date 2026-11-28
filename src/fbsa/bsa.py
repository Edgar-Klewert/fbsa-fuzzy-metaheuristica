"""Bird Swarm Algorithm (Meng et al., 2016) em malha fechada com controlador de parâmetros.
"""
from __future__ import annotations

import numpy as np


def diversidade(X):
    """Distância euclidiana média das aves ao centroide do enxame."""
    return float(np.mean(np.linalg.norm(X - X.mean(axis=0), axis=1)))


def bsa(funcao, dim, lb, ub, controlador, M=1500, pop=30, FQ=3, a1=1.0, a2=1.0,
        janela_estagnacao=50, janela_div=None, seed=None, X0=None, perturbacao=None, callback=None):
    """Executa o BSA. A cada iteração o controlador recebe o estado
    {Iteracao, Diversidade, Estagnacao} e devolve (c1, c2) — malha fechada.

    funcao      : avalia um LOTE de soluções, array (n, dim) → array (n,).
    janela_estagnacao : W, iterações sem melhora que correspondem a Estagnação = 1.
    janela_div  : tamanho da média móvel do sensor de diversidade (padrão FQ).
    perturbacao : (iteracao, fração) → reinicia aleatoriamente essa fração das aves.
    callback    : função(t, X, P, hist) chamada a cada iteração (visualização).
    """
    rng = np.random.default_rng(seed)
    lb = np.full(dim, lb, float) if np.isscalar(lb) else np.asarray(lb, float)
    ub = np.full(dim, ub, float) if np.isscalar(ub) else np.asarray(ub, float)
    X = rng.uniform(lb, ub, (pop, dim)) if X0 is None else np.array(X0, float)
    fit = np.asarray(funcao(X), float)
    P, pfit = X.copy(), fit.copy()
    g = int(np.argmin(pfit))
    gbest, gfit = P[g].copy(), float(pfit[g])
    # referência fixa: dispersão esperada de uma população uniforme no domínio
    D0 = float(np.sqrt(np.sum((ub - lb) ** 2) / 12.0))
    sem_melhora = 0
    eps = np.finfo(float).tiny
    idx = np.arange(pop)
    hist = {k: [] for k in ("best", "c1", "c2", "div", "est", "iter")}

    # filtro do sensor de diversidade: média móvel de FQ medições, que remove
    # a oscilação periódica causada pelo comportamento de voo (a cada FQ iterações)
    janela_div = FQ if janela_div is None else janela_div
    leituras = []

    for t in range(M):
        leituras = (leituras + [diversidade(X) / D0])[-janela_div:]
        estado = {"Iteracao": t / max(M - 1, 1),
                  "Diversidade": min(float(np.mean(leituras)), 1.0),
                  "Estagnacao": min(sem_melhora / janela_estagnacao, 1.0)}
        c1, c2 = controlador(estado)
        for k, v in (("c1", c1), ("c2", c2), ("div", estado["Diversidade"]),
                     ("est", estado["Estagnacao"]), ("iter", estado["Iteracao"])):
            hist[k].append(v)

        if perturbacao is not None and t == perturbacao[0]:
            n = int(round(perturbacao[1] * pop))
            sel = rng.choice(pop, n, replace=False)
            X[sel] = rng.uniform(lb, ub, (n, dim))

        if t % FQ != 0:
            prob = rng.random() * 0.2 + 0.8              # P ∈ [0.8, 1] (Meng)
            forrageia = rng.random(pop) < prob
            # forrageamento (Eq. 1)
            Xf = (X + (P - X) * c1 * rng.random((pop, dim))
                  + (gbest - X) * c2 * rng.random((pop, dim)))
            # vigilância (Eqs. 2–4); k ≠ i escolhido ao acaso
            k = (idx + rng.integers(1, pop, pop)) % pop
            soma = pfit.sum()
            A1 = a1 * np.exp(-pop * pfit / (soma + eps))
            sinal = (pfit - pfit[k]) / (np.abs(pfit[k] - pfit) + eps)
            A2 = a2 * np.exp(np.clip(sinal * pop * pfit[k] / (soma + eps), -50, 50))
            Xv = (X + A1[:, None] * (X.mean(axis=0) - X) * rng.random((pop, dim))
                  + A2[:, None] * (P[k] - X) * rng.uniform(-1, 1, (pop, dim)))
            X = np.where(forrageia[:, None], Xf, Xv)
        else:                                            # voo (Eqs. 5–6)
            FL = rng.random() * 0.4 + 0.5                # FL ∈ [0.5, 0.9] (Meng)
            ordem = np.argsort(pfit)
            prod, scr = ordem[: pop // 2], ordem[pop // 2:]
            Xn = X.copy()
            Xn[prod] = X[prod] + rng.standard_normal((len(prod), dim)) * X[prod]
            seg = rng.choice(prod, len(scr))
            Xn[scr] = X[scr] + (X[seg] - X[scr]) * FL * rng.random((len(scr), dim))
            X = Xn

        X = np.clip(X, lb, ub)
        fit = np.asarray(funcao(X), float)
        melhor = fit < pfit
        P[melhor], pfit[melhor] = X[melhor], fit[melhor]
        g = int(np.argmin(pfit))
        if pfit[g] < gfit - 1e-12:
            gbest, gfit = P[g].copy(), float(pfit[g])
            sem_melhora = 0
        else:
            sem_melhora += 1
        hist["best"].append(gfit)
        if callback is not None:
            callback(t, X, P, hist)

    return gbest, gfit, {k: np.array(v) for k, v in hist.items()}
