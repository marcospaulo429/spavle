"""Figura 1 do artigo. (a) mancha media dos 10 objetos por angulo de camera (treino 42); (b) forca da mancha: ajuste em ate +-30, previsao em +-45; (c) desvio em cm na linha de visao e de lado, uma e duas cameras. Medida principal (2 cm acima)."""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from experimentos import *
sys.argv = ["x"]; plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Nimbus Roman", "STIXGeneral"], "mathtext.fontset": "stix", "font.size": 8, "pdf.fonttype": 42})
A7 = [-45, -30, -15, 0, 15, 30, 45]; AZ, LA, CI, TX = "#2a78d6", "#eb6834", "#898781", "#0b0b0b"; D = {}
for s, v in ((42, v42), (43, v43)):
    a, b = carrega(v, A5, False), carrega(lambda o: f"runs/exp1_45/s{s}/{o}", [45, -45], False); D[s] = {o: np.concatenate([a[o], b[o]])[[A5.index(x) if x in A5 else 5+[45, -45].index(x) for x in A7]] for o in objs}
def cov(m): d = m-np.nanmean(m, -2, keepdims=True); d = d.reshape(len(m), -1, 2); return np.array([np.cov(x[~np.isnan(x[:, 0])].T)*16/15 for x in d])
fig = plt.figure(figsize=(5.5, 1.8)); g = fig.add_gridspec(1, 3, width_ratios=[1.9, .95, .75], wspace=.2, left=.01, right=.99, top=.87, bottom=.24); ax = fig.add_subplot(g[0]); C = np.mean([cov(D[42][o]) for o in objs], 0); phi = np.degrees(np.angle(np.mean([np.exp(1j*np.radians(PHI[o])) for o in objs])))
for i, x in enumerate(A7):
    w, V = np.linalg.eigh(C[i]); t = np.linspace(0, 2*np.pi, 100); e = (V*np.sqrt(w))@np.array([np.cos(t), np.sin(t)]); X = i*3.1; u = np.array([np.cos(np.radians(phi+x)), np.sin(np.radians(phi+x))]); n = [-u[1], u[0]]      # tela: y do mundo para a direita, camera embaixo
    s_ = lambda p: (X+p[1], -p[0]); a, b = s_(-1.45*u), s_(2.35*u); ax.plot([a[0], b[0]], [a[1], b[1]], color=CI, lw=.8, ls=(0, (3, 2)), zorder=1); ax.plot(*b, marker=(3, 0, x), color="#52514e", ms=6, zorder=3)
    q_ = s_(e); novo = abs(x) == 45; ax.fill(*q_, fc=(LA if novo else AZ), alpha=.25, zorder=2); ax.plot(*q_, color=LA if novo else AZ, lw=1.3, zorder=2); mx = V[:, 1]*np.sqrt(w[1]); p1, p2 = s_(mx), s_(-mx); ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=LA if novo else AZ, lw=1.3, zorder=4)
    ax.text(X, 1.75, f"${x:+d}^\\circ$" if x else "$0^\\circ$", ha="center", color=TX)
ax.plot([-1.3, -.3], [-3.05]*2, color=TX, lw=1.2); ax.text(-.1, -3.05, "1 cm", va="center"); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-2.3, 20.9); ax.set_ylim(-3.4, 2.4); ax.set_title("(a) Error spread seen from above, by camera rotation", fontsize=8, loc="left", x=.02)
ax = fig.add_subplot(g[1]); d = np.linspace(-45, 45, 91); I5 = [A7.index(x) for x in A5]; P1, P2, O_, B_ = [], [], [], []; J = np.random.default_rng(0).integers(10, size=(4000, 10))
for s in (42, 43):
    X = np.array([tens(D[s][o]) for o in objs]); O_.append(abs(X).mean(0)); B_.append(np.percentile(abs(X)[J].mean(1), [2.5, 97.5], axis=0)); X5 = X[:, I5]; b = giro(X5, np.array(A5, float))
    for o, x in zip(objs, X5): f, h = np.linalg.lstsq(np.stack([np.ones(5), base(o, A5)], 1), x, rcond=None)[0]; P2.append(abs(f+h*base(o, d))); P1.append(abs((x/np.exp(2j*np.radians(b*np.array(A5)))).mean()))
print("forca observada", [o.round(3) for o in O_], "eixo medio", [round(float(np.degrees(np.arctan2(*np.linalg.eigh(c)[1][::-1, 1]))+90) % 180-90, 1) for c in C], "phi", phi.round(1), "dp cm", np.sqrt([np.linalg.eigvalsh(c)[::-1] for c in C]).round(2).tolist())
ax.plot(d, np.mean(P2, 0), color=AZ, lw=1.6); ax.axhline(np.mean(P1), color=CI, lw=1.4, ls=(0, (4, 2)))
for o, b, m, dx in zip(O_, B_, "os", (-1.6, 1.6)): c = [LA if abs(x) == 45 else AZ for x in A7]; ax.vlines(np.array(A7)+dx, *b, color=c, lw=.9, alpha=.7, zorder=2); ax.scatter(np.array(A7)+dx, o, marker=m, c=c, s=20, ec="w", lw=.6, zorder=3)
ax.plot([-27, -19], [.345]*2, color=AZ, lw=1.6); ax.text(-16, .345, "fixed + camera", color=TX, va="center", fontsize=7); ax.plot([-27, -19], [.285]*2, color=CI, lw=1.4, ls=(0, (3, 1.5))); ax.text(-16, .285, "single rotation", color=TX, va="center", fontsize=7); ax.text(0, .225, "orange: held out", color=TX, va="center", ha="center", fontsize=7)
ax.set(xlabel="Camera rotation (degrees)", ylim=(.19, .78), xticks=[-45, 0, 45]); ax.set_title("(b) Elongation strength", fontsize=8, loc="left"); [ax.spines[k].set_visible(False) for k in ("top", "right")]; ax.tick_params(length=2)
ax = fig.add_subplot(g[2]); K = np.random.default_rng(0).integers(10, size=(4000, 10))
def larg(f, a):      # desvio (cm) na linha de visao e de lado, media dos angulos, por objeto
    M = carrega(f, a, False); L = []
    for o in objs: T = tens(M[o]); tr = np.nanvar(M[o], axis=2).sum(-1).mean(1); r = np.real(T*np.conj(base(o, a))); L.append([np.nanmean(np.sqrt(tr*(1+r)/2)), np.nanmean(np.sqrt(tr*(1-r)/2))])
    return np.array(L)
for i, (n, f, a) in enumerate((("A", v42, A5), ("B", v43, A5), ("views\n$+30^\\circ$", lambda o: f"runs/exp7_centro30/{o}", [30, 0, 15, 45, 60]), ("2 cam.\nseed 1", lambda o: f"runs/exp4_duas/{o}", A5), ("2 cam.\nseed 2", lambda o: f"runs/exp8_duas_s43/{o}", A5))):
    L = larg(f, a); m = L.mean(0); b = np.percentile(L[K].mean(1), [2.5, 97.5], axis=0); print("largura cm", n.replace("\n", " "), m.round(2), b.round(2).tolist())
    for k, (c, mk) in enumerate(((AZ, "o"), (CI, "D"))): ax.vlines(i, b[0, k], b[1, k], color=c, lw=.9, alpha=.7); ax.scatter(i, m[k], c=c, marker=mk, s=20, ec="w", lw=.6, zorder=3)
ax.text(2, 1.56, "along line of sight", color=TX, ha="center", fontsize=7); ax.text(2, .42, "across", color=TX, ha="center", fontsize=7)
ax.set(xlim=(-.5, 4.5), ylim=(0, 1.75), yticks=[0, .5, 1, 1.5]); ax.set_xticks(range(5), ["A", "B", "$+30^\\circ$", "#1", "#2"], fontsize=7); ax.text(3.5, -.44, "2 cameras", ha="center", fontsize=7, color=TX); ax.set_title("(c) Spread (cm)", fontsize=8, loc="left"); [ax.spines[k].set_visible(False) for k in ("top", "right")]; ax.tick_params(length=2)
fig.savefig("paper/figuras/fig1.pdf"); fig.savefig("paper/figuras/fig1.png", dpi=220)
