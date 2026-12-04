"""Replicação do estudo de caso 2 do artigo (CEC2017, Tabelas 3, 4 e 13).

Protocolo (Tabela 3): M = 1500 iterações, população 30, D = 30, FQ = 3, a1 = a2 = 1.
Algoritmos: BSA (c1 = c2 = 1,5), FBSA-FS3 (artigo) e FBSA-FIS3 (extensão do grupo).
30 execuções independentes por função/algoritmo (n = 30, compatível com os Z da Tabela 13).
Teste Z unilateral (H1: média FBSA < média BSA), α = 0,05, Zc = −1,64.

Uso: python scripts/replicacao_completa.py [--execucoes 30] [--processos 2]
Saídas: outputs/replicacao.csv (uma linha por execução), outputs/replicacao_curvas.npz
"""
import argparse
import csv
import os
import sys
import time
from multiprocessing import Pool

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(RAIZ, "src"))

import numpy as np  # noqa: E402

from fbsa import (ControladorFixo, ControladorFuzzy, bsa, fis_estendido,  # noqa: E402
                  fis_original, funcao_cec2017)

FUNCOES = [5, 6, 7, 8, 9, 10, 11, 21, 22, 23]
ALGS = ["BSA", "FBSA-FS3", "FBSA-FIS3"]


def controlador(nome):
    return {"BSA": ControladorFixo, "FBSA-FS3": lambda: ControladorFuzzy(fis_original(3)),
            "FBSA-FIS3": lambda: ControladorFuzzy(fis_estendido())}[nome]()


def tarefa(args):
    fn, nome, semente, dim, M = args
    f, lb, ub, _ = funcao_cec2017(fn, dim)
    r = bsa(f, dim, lb, ub, controlador(nome), M=M, seed=semente)
    return fn, nome, semente, float(r[1]), np.asarray(r[2]["best"], float)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--execucoes", type=int, default=30)
    p.add_argument("--processos", type=int, default=2)
    p.add_argument("--dim", type=int, default=30)
    p.add_argument("--iter", type=int, default=1500)
    a = p.parse_args()
    tarefas = [(fn, alg, s, a.dim, a.iter) for fn in FUNCOES for alg in ALGS for s in range(a.execucoes)]
    t0 = time.time()
    with Pool(a.processos) as pool:
        res = []
        for i, r in enumerate(pool.imap_unordered(tarefa, tarefas, chunksize=4), 1):
            res.append(r)
            if i % 60 == 0:
                print(f"{i}/{len(tarefas)}  {time.time() - t0:.0f}s", flush=True)
    res.sort(key=lambda r: (r[0], ALGS.index(r[1]), r[2]))
    os.makedirs(os.path.join(RAIZ, "outputs"), exist_ok=True)
    with open(os.path.join(RAIZ, "outputs", "replicacao.csv"), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["funcao", "algoritmo", "semente", "melhor"])
        for fn, alg, s, v, _ in res:
            w.writerow([fn, alg, s, v])
    curvas = {f"F{fn}_{alg}": np.mean([r[4] for r in res if r[0] == fn and r[1] == alg], axis=0)
              for fn in FUNCOES for alg in ALGS}
    np.savez_compressed(os.path.join(RAIZ, "outputs", "replicacao_curvas.npz"), **curvas)
    print(f"{len(res)} execuções em {time.time() - t0:.0f} s")
