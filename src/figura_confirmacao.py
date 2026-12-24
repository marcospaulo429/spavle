"""Figura do resumo: inclinacao por objeto e giro comum, nos dois treinos (alvo no fechamento)."""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import origem as O
from resumir import ler, inclinacao
NOME = dict(alphabet_soup="alphabet soup", butter="butter", ketchup="ketchup", milk="milk", chocolate_pudding="chocolate pudding", tomato_sauce="tomato sauce", cream_cheese="cream cheese", salad_dressing="salad dressing", bbq_sauce="bbq sauce", orange_juice="orange juice")
objs = list(NOME); fig, ax = plt.subplots(figsize=(8, 6.6), facecolor="#fcfcfb"); ax.set_facecolor("#fcfcfb")
for nome, flag, cor, dy, m in (("Treino 1 (semente 42)", False, "#2a78d6", .16, "o"), ("Treino 2 (semente 43)", True, "#eb6834", -.16, "s")):
    sys.argv = ["x"]+(["--s43"] if flag else []); R = {o: ler(O.pasta(o), atual=True) for o in objs}
    L = [(r["inclinacao"], r["ic"]) for r in (inclinacao(R[o], O.ANG) for o in objs)]+[(O.ajuste({o: O.tensores(R, o) for o in objs}), O.boot_tensor(R, objs))]
    for i, (b, ic) in enumerate(L):
        y = -i-(.6 if i == len(objs) else 0)+dy; ax.plot(ic, [y, y], color=cor, lw=2, solid_capstyle="round"); ax.plot(b, y, m, color=cor, ms=8, mec="#fcfcfb", mew=1.5, label=nome if i == 0 else None)
        if i == len(objs): ax.text(ic[1]+.06, y, f"{b:.2f}".replace(".", ","), va="center", fontsize=9.5, color="#0b0b0b", bbox=dict(fc="#fcfcfb", ec="none", pad=.5))
for x, t in ((0, "não gira"), (1, "gira junto")): ax.axvline(x, color="#898781", lw=1, zorder=0); ax.text(x, .62, t, ha="center", fontsize=9, color="#52514e", bbox=dict(fc="#fcfcfb", ec="none", pad=1.5))
ax.axhline(-9.8, color="#e1e0d9", lw=1); ax.set_yticks([*-np.arange(10.), -10.6], [*NOME.values(), "TODOS (giro comum)"]); ax.set_ylim(-11.2, 1); ax.set_xlim(-2.2, 2.2)
ax.set_xlabel("Graus que a mancha gira para cada grau da câmera (intervalo de 95%)", color="#52514e"); ax.tick_params(length=0, colors="#52514e"); [s.set_visible(False) for s in ax.spines.values()]
ax.set_title("A direção do erro acompanha a câmera só em parte", loc="left", fontsize=13, color="#0b0b0b", pad=30); ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2, frameon=False, fontsize=9.5)
fig.tight_layout(); fig.savefig("resultados/confirmacao.png", dpi=160)
