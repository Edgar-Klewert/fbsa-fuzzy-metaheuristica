"""
Simulação em tempo real do BSA controlado pelo sistema fuzzy (malha fechada).

Painéis (atualizados a cada iteração):
  1. Enxame sobre o contorno da função (D=2) ou projeção PCA (D>2).
  2. Melhor aptidão (erro até o ótimo, escala log).
  3. Variável controlada (diversidade) e estagnação — sensores do controlador.
  4. Ação de controle: c1 e c2 calculados pelo FIS.
  5. Fuzzificação: grau de pertinência das 3 entradas crisp.
  6. Regras ativadas (força de disparo das 27 regras).
  7. Saída c1: conjuntos implicados, agregação (max) e centroide.
  8. Saída c2: idem.

Uso:
  python scripts/simulacao_tempo_real.py                  # F5 (Rastrigin), D=2, ao vivo
  python scripts/simulacao_tempo_real.py --funcao 9 --dim 30 --iter 600
  python scripts/simulacao_tempo_real.py --perturbar 300  # reinicia 50% das aves em t=300
  python scripts/simulacao_tempo_real.py --salvar outputs/sim.gif # grava um GIF em vez de abrir janela
"""
import argparse
import matplotlib
import numpy as np

p = argparse.ArgumentParser()
p.add_argument("--funcao", type=int, default=5, help="número oficial CEC2017 (padrão 5)")
p.add_argument("--dim", type=int, default=2, help="dimensão: 2, 10, 20, 30, 50 ou 100")
p.add_argument("--iter", type=int, default=300, help="número de iterações")
p.add_argument("--pop", type=int, default=30)
p.add_argument("--seed", type=int, default=1)
p.add_argument("--perturbar", type=int, default=None, help="iteração da perturbação")
p.add_argument("--intervalo", type=int, default=60, help="ms entre quadros")
p.add_argument("--salvar", default=None, help="arquivo .gif para gravar")
args = p.parse_args()

if args.salvar:
    matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

from fbsa import ControladorFuzzy, bsa, fis_estendido, funcao_cec2017, trimf

fis = fis_estendido()
f, lb, ub, fopt = funcao_cec2017(args.funcao, args.dim)

# a simulação é gerada iteração a iteração dentro da animação (gerador)
def gerador():
    import queue
    import threading
    q = queue.Queue(maxsize=5)
    def cb(t, X, P, hist):
        q.put(dict(t=t, X=X.copy(), best=hist["best"][-1],
                   c=(hist["c1"][-1], hist["c2"][-1]),
                   estado=dict(Iteracao=hist["iter"][-1], Diversidade=hist["div"][-1],
                               Estagnacao=hist["est"][-1])))
    pert = (args.perturbar, 0.5) if args.perturbar is not None else None
    th = threading.Thread(target=bsa, daemon=True,
                          kwargs=dict(funcao=f, dim=args.dim, lb=lb, ub=ub,
                                      controlador=ControladorFuzzy(fis), M=args.iter,
                                      pop=args.pop, seed=args.seed, perturbacao=pert,
                                      callback=cb))
    th.start()
    for _ in range(args.iter):
        yield q.get()

# ---- figura ---------------------------------------------------------------
fig = plt.figure(figsize=(15, 8.5))
gs = fig.add_gridspec(3, 4, hspace=0.55, wspace=0.35)
ax_sw = fig.add_subplot(gs[0:2, 0])
ax_fit = fig.add_subplot(gs[0, 1]); ax_div = fig.add_subplot(gs[1, 1])
ax_c = fig.add_subplot(gs[2, 0:2])
ax_mu = fig.add_subplot(gs[0, 2:4]); ax_rg = fig.add_subplot(gs[1, 2:4])
ax_o1 = fig.add_subplot(gs[2, 2]); ax_o2 = fig.add_subplot(gs[2, 3])
titulo = fig.suptitle("")

if args.dim == 2:
    g = np.linspace(lb, ub, 160)
    GX, GY = np.meshgrid(g, g)
    Z = f(np.c_[GX.ravel(), GY.ravel()]).reshape(GX.shape)
    ax_sw.contourf(GX, GY, np.log10(Z - fopt + 1), 30, cmap="viridis")
    ax_sw.set_title(f"Enxame — F{args.funcao} (D=2)")
else:
    ax_sw.set_title(f"Enxame — F{args.funcao} (projeção PCA, D={args.dim})")
pts = ax_sw.scatter([], [], c="red", s=18, edgecolors="white", linewidths=0.4)
ax_sw.set_xlim(lb, ub); ax_sw.set_ylim(lb, ub)

hist = {k: [] for k in ("t", "err", "div", "est", "c1", "c2")}
l_fit, = ax_fit.semilogy([], [], color="k"); ax_fit.set_title("Erro do melhor (f − f*)")
l_div, = ax_div.plot([], [], label="diversidade (controlada)")
l_est, = ax_div.plot([], [], label="estagnação", alpha=0.7)
ax_div.set_ylim(-0.02, 1.05); ax_div.legend(fontsize=7, loc="upper right"); ax_div.set_title("Sensores")
l_c1, = ax_c.plot([], [], label="c1 (cognitivo)"); l_c2, = ax_c.plot([], [], label="c2 (social)")
ax_c.set_ylim(0.6, 2.6); ax_c.legend(fontsize=8, loc="upper right"); ax_c.set_title("Ação de controle (saída do FIS)")
for a in (ax_fit, ax_div, ax_c):
    a.set_xlim(0, args.iter)
if args.perturbar is not None:
    for a in (ax_fit, ax_div, ax_c):
        a.axvline(args.perturbar, color="red", ls=":", lw=1)

nomes_ent = [v.nome for v in fis.entradas]
termos = ["Baixa", "Media", "Alta"]
cores = {"Baixa": "tab:blue", "Media": "tab:orange", "Alta": "tab:green"}
x_pos = np.arange(len(nomes_ent))
barras_mu = {t: ax_mu.bar(x_pos + (i - 1) * 0.27, [0] * 3, 0.27, color=cores[t], label=t)
             for i, t in enumerate(termos)}
ax_mu.set_xticks(x_pos); ax_mu.set_ylim(0, 1.05); ax_mu.legend(fontsize=7, ncol=3)
ax_mu.set_title("Fuzzificação das entradas crisp")
barras_rg = ax_rg.bar(np.arange(1, 28), [0] * 27, color="tab:purple")
ax_rg.set_ylim(0, 1.05); ax_rg.set_xticks(range(1, 28, 2)); ax_rg.set_title("Força de disparo das 27 regras")
ax_rg.set_xlabel("regra")

def desenhar_saida(ax, nome, interno, y):
    ax.cla()
    u = interno["universo"]
    for s in fis.saidas:
        if s.nome == nome:
            for t, prm in s.termos.items():
                ax.plot(u, trimf(u, prm), color=cores[t], lw=0.8, alpha=0.5)
    ax.fill_between(u, interno["agregado"], color="tab:purple", alpha=0.45, label="agregação")
    ax.axvline(y, color="red", lw=2, label=f"centroide = {y:.2f}")
    ax.set_ylim(0, 1.05); ax.set_title(f"Saída {nome}"); ax.legend(fontsize=7, loc="upper right")


def atualizar(q):
    t, X = q["t"], q["X"]
    if args.dim == 2:
        xy = X
    else:
        Xc = X - X.mean(axis=0)
        _, _, Vt = np.linalg.svd(Xc, full_matrices=False)
        xy = Xc @ Vt[:2].T
        ax_sw.set_xlim(xy[:, 0].min() - 1, xy[:, 0].max() + 1)
        ax_sw.set_ylim(xy[:, 1].min() - 1, xy[:, 1].max() + 1)
    pts.set_offsets(xy)
    r, d = fis.avaliar(detalhes=True, **q["estado"])
    hist["t"].append(t); hist["err"].append(max(q["best"] - fopt, 1e-8))
    hist["div"].append(q["estado"]["Diversidade"]); hist["est"].append(q["estado"]["Estagnacao"])
    hist["c1"].append(r["c1"]); hist["c2"].append(r["c2"])
    l_fit.set_data(hist["t"], hist["err"]); ax_fit.relim(); ax_fit.autoscale_view(scalex=False)
    l_div.set_data(hist["t"], hist["div"]); l_est.set_data(hist["t"], hist["est"])
    l_c1.set_data(hist["t"], hist["c1"]); l_c2.set_data(hist["t"], hist["c2"])
    for t_ in termos:
        for b, v in zip(barras_mu[t_], nomes_ent):
            b.set_height(d["pertinencias"][v][t_])
    ax_mu.set_xticklabels([f"{v}\n= {q['estado'][v]:.2f}" for v in nomes_ent], fontsize=8)
    for b, w in zip(barras_rg, d["ativacoes"]):
        b.set_height(w)
    desenhar_saida(ax_o1, "c1", d["saidas"]["c1"], r["c1"])
    desenhar_saida(ax_o2, "c2", d["saidas"]["c2"], r["c2"])
    titulo.set_text(f"BSA + FIS-3 (Mamdani) em malha fechada — iteração {t + 1}/{args.iter}   "
                    f"erro = {q['best'] - fopt:.3g}   c1 = {r['c1']:.2f}   c2 = {r['c2']:.2f}")
    return []


anim = FuncAnimation(fig, atualizar, frames=gerador, interval=args.intervalo,
                     blit=False, repeat=False, cache_frame_data=False, save_count=args.iter)
if args.salvar:
    anim.save(args.salvar, writer=PillowWriter(fps=12), dpi=70)
    print("GIF salvo em", args.salvar)
else:
    plt.show()
