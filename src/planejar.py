"""Exploratorio, so CPU: numeros que dimensionam os proximos experimentos. uso: python src/planejar.py outros|poder|demos|falha"""
import sys, json
from partes import *
parte = sys.argv[1]; r = np.random.default_rng(0); h = 2
def antes(d, R):
    """mao - alvo inicial, 2 cm acima do fechamento e com o alvo ainda parado"""
    L = {x["id"]: np.load(f"{d}/passos/{x['id']}.npy") for x in R}
    def v(x):
        a = L[x["id"]]; i = np.flatnonzero(a[:x["t"]+1, 2] >= a[x["t"], 2]+h/100)
        return (a[i[-1], :2]-np.array(x["alvo_inicial"][:2]))*100 if len(i) and np.linalg.norm(a[i[-1], 7:9]-a[0, 7:9]) < .002 else [np.nan]*2
    return v
def um(nome, d, o, angs):
    R = ler(d); M = cubo(R, angs, antes(d, R)); a = np.array(angs, float); T = tens(M); X = lambda t: np.linalg.lstsq(np.stack([np.ones(len(a)), base(o, a)], 1), t, rcond=None)[0]
    TB = [tens(reamostra(M, r)) for _ in range(2000)]; B = np.array([X(t) for t in TB]); f, g = X(T); gi = [giro([t], a) for t in TB]
    print(nome, "n", (~np.isnan(M[..., 0])).sum((1, 2)).tolist(), "eixos", [eixo(t) for t in T], "forca", abs(T).round(2).tolist(), "| giro", round(giro([T], a), 2), q(gi), "| f", round(abs(f), 2), "eixo", eixo(f), "| g real", round(g.real, 2), q(B[:, 1].real))
if parte == "outros":
    c = O.ANG; um("soup 5cm s42", "runs/fase2/2_giro_varias", "alphabet_soup", c); um("soup 5cm s43", "runs/robustez/3_s43_alphabet_soup", "alphabet_soup", c); um("butter 5cm s42", "runs/robustez/1_butter", "butter", c); um("UMA soup 5cm", "runs/fase2/2_giro_uma", "alphabet_soup", [0, -15, -5, 5, 15])
    um("varias soup so 0,+-15", "runs/fase2/2_giro_varias", "alphabet_soup", [0, -15, 15])
if parte == "poder":
    for s in (42, 43):
        M = {}
        for o in objs: R = ler(pasta(o, s)); M[o] = cubo(R, v=antes(pasta(o, s), R))
        for a in ([0, 1, 2, 3, 4], [0, 2, 3]):
            os_ = [r.choice(objs, 10) for _ in range(600)]; TB = [[tens(reamostra(M[o][a], r)) for o in k] for k in os_]; G = np.array([mistura(t, k, ANG[a]) for t, k in zip(TB, os_)]); b = [giro(t, ANG[a]) for t in TB]
            print(s, ANG[a], "giro dp", round(float(np.std(b)), 3), q(b), "g real dp", round(float(np.std(G[:, 1].real)), 3), q(G[:, 1].real))
if parte == "demos":        # da para escolher metade das demos com mancha redonda, ou com o eixo de lado, sem mudar o resto?
    D = demos()
    def escolhe(e, alvo, n=25):
        best = None
        for _ in range(6):
            I = r.permutation(len(e)); s, fo = list(I[:n]), list(I[n:]); c = abs(td(e[s])-alvo)
            for _ in range(1500):
                i, j = r.integers(n), r.integers(len(fo)); s[i], fo[j] = fo[j], s[i]; k = abs(td(e[s])-alvo)
                if k < c: c = k
                else: s[i], fo[j] = fo[j], s[i]
            if best is None or c < best[0]: best = (c, list(s))
        return best[1]
    for o in objs:
        e = D[o]; l = [o, len(e), "todas", eixo(td(e)), round(abs(td(e)), 2)]
        for n, a in (("redonda", 0), ("de lado", -1.)): s = escolhe(e, a); C = np.cov(e[s].T); l += [n, eixo(td(e[s])), round(abs(td(e[s])), 2), "dp cm", np.sqrt(np.diag(C)).round(2).tolist()]
        print(*l, "dp todas", e.std(0).round(2).tolist())
if parte == "falha":        # erro na linha de visao x de lado, e quanto cada um custa em pega
    for s in (42, 43):
        A_, B_, Y, O_ = [], [], [], []
        for i, o in enumerate(objs):
            R = ler(pasta(o, s)); M = cubo(R, v=antes(pasta(o, s), R)); Pg = cubo(R, v=lambda x: [x["pegou"], 0])[..., 0]; E = M-np.nanmean(M, 2, keepdims=True); c = np.radians(ANG+PHI[o])[:, None, None]
            A_.append((E[..., 0]*np.cos(c)+E[..., 1]*np.sin(c)).ravel()); B_.append((-E[..., 0]*np.sin(c)+E[..., 1]*np.cos(c)).ravel()); Y.append(Pg.ravel())
        a, b, y = map(np.concatenate, (A_, B_, Y)); k = ~np.isnan(a) & ~np.isnan(y); a, b, y = a[k], b[k], y[k]
        print(s, "dp linha de visao", a.std().round(2), "de lado", b.std().round(2), "cm; razao de variancia", round(a.var()/b.var(), 2), "| pegou por |erro| na linha de visao <.5,.5-1,1-2,>2:", [f"{y[(abs(a) >= u) & (abs(a) < v)].mean():.2f} (n {((abs(a) >= u) & (abs(a) < v)).sum()})" for u, v in ((0, .5), (.5, 1), (1, 2), (2, 99))], "de lado:", [f"{y[(abs(b) >= u) & (abs(b) < v)].mean():.2f} (n {((abs(b) >= u) & (abs(b) < v)).sum()})" for u, v in ((0, .5), (.5, 1), (1, 2), (2, 99))])
