"""Compara a replicação com a Tabela 13 do artigo: tabela lado a lado, teste Z e figuras.

Lê outputs/replicacao.csv e outputs/replicacao_curvas.npz (gerados por replicacao_completa.py).
Saídas: outputs/comparacao_artigo.csv, outputs/comparacao_artigo.md,
        outputs/figuras/replicacao_medias.png, replicacao_curvas.png, replicacao_zscore.png
"""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT = os.path.join(RAIZ, "outputs")
FIG = os.path.join(OUT, "figuras")
os.makedirs(FIG, exist_ok=True)
ZC = -1.64
# Tabela 13: média BSA, dp BSA, média FBSA, dp FBSA, Z publicado
PUB = {5: (839.55, 4.30, 712.74, 7.44, -80.83), 6: (673.23, 1.19, 641.39, 1.26, -100.75),
       7: (1354.97, 8.70, 1044.43, 8.41, -140.57), 8: (1075.02, 6.52, 986.26, 3.16, -67.10),
       9: (7601.72, 217.87, 3300.65, 105.02, -97.40), 10: (7242.97, 78.28, 7240.19, 119.18, -0.11),
       11: (5348.57, 335.48, 1702.34, 250.48, -47.70), 21: (2644.52, 8.46, 2486.35, 4.51, -90.37),
       22: (8183.92, 96.92, 3922.18, 261.25, -83.77), 23: (3352.21, 13.05, 2980.71, 13.70, -107.54)}
FUNCOES = list(PUB)

dados = {}
with open(os.path.join(OUT, "replicacao.csv")) as fh:
    for r in csv.DictReader(fh):
        dados.setdefault((int(r["funcao"]), r["algoritmo"]), []).append(float(r["melhor"]))


def z(a, b):  # H1: média(a) < média(b)
    a, b = np.array(a), np.array(b)
    return (a.mean() - b.mean()) / np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))


linhas = []
for fn in FUNCOES:
    B, F, E = dados[(fn, "BSA")], dados[(fn, "FBSA-FS3")], dados[(fn, "FBSA-FIS3")]
    pb = PUB[fn]
    zr, ze = z(F, B), z(E, B)
    linhas.append(dict(funcao=fn, bsa_m=np.mean(B), bsa_s=np.std(B, ddof=1), fbsa_m=np.mean(F), fbsa_s=np.std(F, ddof=1),
                       z=zr, sig="S" if zr < ZC else "NS", fis3_m=np.mean(E), fis3_s=np.std(E, ddof=1), z_fis3=ze,
                       sig_fis3="S" if ze < ZC else "NS",
                       art_bsa=pb[0], art_fbsa=pb[2], art_z=pb[4], art_sig="S" if pb[4] < ZC else "NS",
                       melhora_rep=100 * (np.mean(B) - np.mean(F)) / np.mean(B),
                       melhora_art=100 * (pb[0] - pb[2]) / pb[0],
                       desvio_bsa=100 * (np.mean(B) - pb[0]) / pb[0], desvio_fbsa=100 * (np.mean(F) - pb[2]) / pb[2]))
with open(os.path.join(OUT, "comparacao_artigo.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(linhas[0])); w.writeheader(); w.writerows(linhas)

md = ["| F | BSA (rep.) | FBSA-FS3 (rep.) | Z rep. | Ev. | BSA (artigo) | FBSA (artigo) | Z art. | Ev. | Melhora rep. | Melhora art. |",
      "|---|---|---|---|---|---|---|---|---|---|---|"]
for l in linhas:
    md.append(f"| {l['funcao']} | {l['bsa_m']:.2f} ± {l['bsa_s']:.2f} | {l['fbsa_m']:.2f} ± {l['fbsa_s']:.2f} | {l['z']:.2f} | {l['sig']} | "
              f"{l['art_bsa']:.2f} | {l['art_fbsa']:.2f} | {l['art_z']:.2f} | {l['art_sig']} | {l['melhora_rep']:.1f}% | {l['melhora_art']:.1f}% |")
nS = sum(l["sig"] == "S" for l in linhas); nA = sum(l["art_sig"] == "S" for l in linhas)
nC = sum(l["sig"] == l["art_sig"] for l in linhas)
nF = sum(l["fbsa_m"] < l["bsa_m"] for l in linhas)
nE = sum(l["sig_fis3"] == "S" for l in linhas)
md += ["", f"Significativos (Z < {ZC}): replicação {nS}/10, artigo {nA}/10. Mesma conclusão estatística em {nC}/10 funções. "
       f"FBSA-FS3 com média menor que o BSA em {nF}/10. Extensão FIS-3 significativa em {nE}/10."]
open(os.path.join(OUT, "comparacao_artigo.md"), "w").write("\n".join(md))
print("\n".join(md))

# figuras
x = np.arange(len(FUNCOES)); w = 0.2
fig, ax = plt.subplots(figsize=(11, 4.6))
ax.bar(x - 1.5 * w, [l["bsa_m"] for l in linhas], w, label="BSA (replicação)", color="#8D99AE")
ax.bar(x - 0.5 * w, [l["fbsa_m"] for l in linhas], w, label="FBSA-FS3 (replicação)", color="#1F77B4")
ax.bar(x + 0.5 * w, [l["art_bsa"] for l in linhas], w, label="BSA (artigo)", color="#D9D9D9", hatch="//")
ax.bar(x + 1.5 * w, [l["art_fbsa"] for l in linhas], w, label="FBSA (artigo)", color="#9ECAE9", hatch="//")
ax.set_yscale("log"); ax.set_xticks(x); ax.set_xticklabels([f"F{f}" for f in FUNCOES])
ax.set_ylabel("Melhor valor médio (escala log)"); ax.legend(ncol=2, fontsize=8); ax.grid(axis="y", alpha=.3)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "replicacao_medias.png"), dpi=160); plt.close(fig)

fig, ax = plt.subplots(figsize=(10, 4.4))
ax.bar(x - 0.2, [l["z"] for l in linhas], 0.4, label="Z replicação", color="#1F77B4")
ax.bar(x + 0.2, [l["art_z"] for l in linhas], 0.4, label="Z artigo", color="#9ECAE9", hatch="//")
ax.axhline(ZC, color="crimson", ls="--", label="Zc = −1,64")
ax.set_xticks(x); ax.set_xticklabels([f"F{f}" for f in FUNCOES]); ax.set_ylabel("Estatística Z (menor = FBSA melhor)")
ax.legend(fontsize=8); ax.grid(axis="y", alpha=.3)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "replicacao_zscore.png"), dpi=160); plt.close(fig)

cv = np.load(os.path.join(OUT, "replicacao_curvas.npz"))
fig, axs = plt.subplots(2, 5, figsize=(14, 5.4), sharex=True)
for ax, fn in zip(axs.ravel(), FUNCOES):
    for alg, cor in (("BSA", "#8D99AE"), ("FBSA-FS3", "#1F77B4"), ("FBSA-FIS3", "#E4572E")):
        ax.plot(cv[f"F{fn}_{alg}"], color=cor, lw=1.3, label=alg)
    ax.set_yscale("log"); ax.set_title(f"F{fn}", fontsize=10); ax.grid(alpha=.3)
axs[0, 0].legend(fontsize=7); fig.supxlabel("Iteração"); fig.supylabel("Melhor valor (média de 30 execuções)")
fig.tight_layout(); fig.savefig(os.path.join(FIG, "replicacao_curvas.png"), dpi=160); plt.close(fig)
