"""Gera as figuras estáticas do sistema fuzzy em outputs/figuras/ (para slides e README).

Uso: python scripts/gerar_figuras.py
"""
import os
import sys

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(RAIZ, "src"))

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from fbsa import C1, C2, DIV, EST, ITER, fis_estendido, trimf  # noqa: E402

DEST = os.path.join(RAIZ, "outputs", "figuras")
os.makedirs(DEST, exist_ok=True)
fis = fis_estendido()

# 1. funções de pertinência
fig, axs = plt.subplots(1, 5, figsize=(22, 3.4))
for ax, v in zip(axs, [ITER, DIV, EST, C1, C2]):
    u = v.grid()
    for t, prm in v.termos.items():
        ax.plot(u, trimf(u, prm), lw=2, label=t)
    ax.set_title(v.nome); ax.set_ylim(-0.02, 1.05); ax.legend(fontsize=8); ax.grid(alpha=0.3)
fig.tight_layout(); fig.savefig(os.path.join(DEST, "funcoes_pertinencia.png"), dpi=120); plt.close(fig)

# 2. superfícies (um par de entradas por figura, terceira fixa)
pares = [("Iteracao", "Diversidade", {"Estagnacao": 0.8}),
         ("Iteracao", "Estagnacao", {"Diversidade": 0.3}),
         ("Diversidade", "Estagnacao", {"Iteracao": 0.3})]
g = np.linspace(0, 1, 31)
for a, b, fixo in pares:
    A, B = np.meshgrid(g, g)
    Z = {s: np.zeros_like(A) for s in ("c1", "c2")}
    for i in range(len(g)):
        for j in range(len(g)):
            r = fis.avaliar(**{a: A[i, j], b: B[i, j]}, **fixo)
            Z["c1"][i, j], Z["c2"][i, j] = r["c1"], r["c2"]
    fig = plt.figure(figsize=(11, 4.5))
    for k, s in enumerate(("c1", "c2")):
        ax = fig.add_subplot(1, 2, k + 1, projection="3d")
        ax.plot_surface(A, B, Z[s], cmap="viridis", edgecolor="none")
        ax.set_xlabel(a); ax.set_ylabel(b); ax.set_zlabel(s); ax.set_zlim(0.7, 2.5)
        ax.set_title(f"{s}: {a} × {b} ({', '.join(f'{x}={y}' for x, y in fixo.items())})", fontsize=9)
        ax.view_init(28, -130)
    fig.tight_layout(); fig.savefig(os.path.join(DEST, f"superficie_{a}_{b}.png"), dpi=120); plt.close(fig)

print("figuras salvas em", DEST)
