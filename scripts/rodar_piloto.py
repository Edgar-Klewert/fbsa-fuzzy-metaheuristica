"""Teste piloto: BSA fixo × FBSA-FS3 (artigo) × FBSA-FIS3 (extensão) em funções CEC2017.

Uso:
  python scripts/rodar_piloto.py                       # F5, F9, F22 — 10 execuções
  python scripts/rodar_piloto.py --funcoes 5 6 7 --execucoes 30
Salva outputs/piloto.csv (uma linha por execução) e imprime média ± desvio.
"""
import argparse
import csv
import os
import sys
import time

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(RAIZ, "src"))

import numpy as np  # noqa: E402

from fbsa import (ControladorFixo, ControladorFuzzy, bsa, fis_estendido,  # noqa: E402
                  fis_original, funcao_cec2017)

# Tabela 13 do artigo: (média BSA, dp BSA, média FBSA, dp FBSA)
PUBLICADO = {5: (839.55, 4.30, 712.74, 7.44), 6: (673.23, 1.19, 641.39, 1.26),
             7: (1354.97, 8.70, 1044.43, 8.41), 8: (1075.02, 6.52, 986.26, 3.16),
             9: (7601.72, 217.87, 3300.65, 105.02), 10: (7242.97, 78.28, 7240.19, 119.18),
             11: (5348.57, 335.48, 1702.34, 250.48), 21: (2644.52, 8.46, 2486.35, 4.51),
             22: (8183.92, 96.92, 3922.18, 261.25), 23: (3352.21, 13.05, 2980.71, 13.70)}

p = argparse.ArgumentParser()
p.add_argument("--funcoes", type=int, nargs="+", default=[5, 9, 22])
p.add_argument("--execucoes", type=int, default=10)
p.add_argument("--dim", type=int, default=30)
p.add_argument("--iter", type=int, default=1500)
p.add_argument("--saida", default=os.path.join(RAIZ, "outputs", "piloto.csv"))
a = p.parse_args()

algoritmos = {"BSA": ControladorFixo(), "FBSA-FS3": ControladorFuzzy(fis_original(3)),
              "FBSA-FIS3": ControladorFuzzy(fis_estendido())}
linhas, t0 = [], time.time()
for fn in a.funcoes:
    f, lb, ub, _ = funcao_cec2017(fn, a.dim)
    print(f"\nF{fn} — {f.nome}")
    for nome, ctl in algoritmos.items():
        r = np.array([bsa(f, a.dim, lb, ub, ctl, M=a.iter, seed=s)[1] for s in range(a.execucoes)])
        linhas += [{"funcao": fn, "algoritmo": nome, "semente": s, "melhor": v} for s, v in enumerate(r)]
        print(f"  {nome:10s} {r.mean():10.2f} ± {r.std(ddof=1):8.2f}")
    if fn in PUBLICADO:
        pb = PUBLICADO[fn]
        print(f"  {'artigo':10s} BSA {pb[0]:.2f} ± {pb[1]:.2f} | FBSA {pb[2]:.2f} ± {pb[3]:.2f}")

os.makedirs(os.path.dirname(a.saida), exist_ok=True)
with open(a.saida, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["funcao", "algoritmo", "semente", "melhor"])
    w.writeheader(); w.writerows(linhas)
print(f"\n{len(linhas)} execuções em {time.time() - t0:.0f} s → {a.saida}")
