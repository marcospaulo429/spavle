"""Exploratorio, so CPU: separa a mancha em parte fixa no mundo (f) e parte presa na camera (g), e compara com as demos.
Tensor dobrado t = (Cxx-Cyy+2iCxy)/traco. Modelo: t(ang) = f + g*exp(2i(ang+phi)), phi = direcao alvo->camera em 0 grau.
g > 0 real = alongada na linha de visao; g < 0 = alongada de lado. uso: python src/partes.py PARTE"""
import sys, json, numpy as np, analise as A
from cena import ALVOS, CAM0
from resumir import ler
import origem as O
objs = [*O.LUGAR["A"], *O.LUGAR["B"]]; ANG = np.array(O.ANG, float); P = np.repeat(np.arange(9), 16)
PHI = {o: np.degrees(np.arctan2(*(CAM0[:2]-ALVOS[o])[::-1])) for o in objs}
def pasta(o, s): sys.argv = ["x"]+(["--s43"] if s == 43 else []); return O.pasta(o)
def cubo(R, angs=O.ANG, v=lambda x: x["e"]):
    m = np.full((len(angs), 9, 16, 2), np.nan)
    for x in R:
        if x["ok"] and x["angulo"] in angs: m[angs.index(x["angulo"]), x["pos"], x["pose"]] = v(x)
    return m
def tens(m):
    """m: (..., 9, 16, 2) -> tensor e media por angulo"""
    k = (~np.isnan(m[..., 0])).sum(-1, keepdims=True)[..., None]; x = np.nan_to_num(m); mu = x.sum(-2, keepdims=True)/np.maximum(k, 1); d = np.where(np.isnan(m), 0, x-mu)
    C = np.einsum("...pqi,...pqj->...ij", d, d); return (C[..., 0, 0]-C[..., 1, 1]+2j*C[..., 0, 1])/np.trace(C, axis1=-2, axis2=-1)
def base(o, angs): return np.exp(2j*np.radians(np.asarray(angs, float)+PHI[o]))
def mistura(T, os_, angs):      # T: (obj, ang); f e g comuns a todos
    X = np.concatenate([np.stack([np.ones(len(angs)), base(o, angs)], 1) for o in os_]); return np.linalg.lstsq(X, np.concatenate(T), rcond=None)[0]
def reamostra(M, r):
    ip = r.integers(9, size=9); iq = r.integers(16, size=(9, 16)); return M[:, ip[:, None], iq]
def giro(T, angs, grade=np.linspace(-2, 3, 251)): return float(grade[np.argmax(np.abs(np.asarray(T)@np.exp(-2j*np.radians(np.outer(angs, grade)))).sum(0))])
def q(x): return np.percentile(x, [2.5, 97.5]).round(2).tolist()
eixo = lambda z: round(float(np.degrees(np.angle(z))/2 % 180), 1)
def demos():
    out = {}
    for i in range(10):
        d = json.load(open(f"dados/fase2/{i}.json")); F = np.load(f"dados/fase2/{i}.npz")["fechos"]; out[d["objeto"]] = (F[:, :2]-F[:, 3:5])*100
    return out
def td(e): C = np.cov(e.T); return (C[0, 0]-C[1, 1]+2j*C[0, 1])/np.trace(C)
if __name__ == "__main__":
    parte = sys.argv[1]; r = np.random.default_rng(0)
    if parte in ("42", "43"):
        s = int(parte)
        for nome, kw in (("fechamento", dict(atual=True)), ("inicial", {})):
            M = {o: cubo(ler(pasta(o, s), **kw)) for o in objs}; T = [tens(M[o]) for o in objs]; f, g = mistura(T, objs, ANG); B = []; G = []; L = []
            for _ in range(2000):
                os_ = r.choice(objs, 10); Tb = [tens(reamostra(M[o], r)) for o in os_]; B.append(mistura(Tb, os_, ANG))
            B = np.array(B); np.save(f"runs/partes/T_{s}_{nome}.npy", np.array(T))
            print(s, nome, "fixa |f|", round(abs(f), 2), q(abs(B[:, 0])), "eixo", eixo(f), "ic", (eixo(f)+np.percentile(A.dif_eixo(np.degrees(np.angle(B[:, 0]))/2 % 180, eixo(f)), [2.5, 97.5])).round(1).tolist())
            print("   camera g real (linha de visao)", round(g.real, 2), q(B[:, 1].real), "imag", round(g.imag, 2), q(B[:, 1].imag), "| parte da camera g/(f+g)", round(abs(g)/(abs(f)+abs(g)), 2), q(abs(B[:, 1])/(abs(B[:, 0])+abs(B[:, 1]))))
            # centro da mancha: m(ang) = m0 + R(ang+phi) mc
            Z = {o: np.nanmean(np.nanmean(M[o], 2), 1)@[1, 1j] for o in objs}
            def centro(zs, os_): X = np.concatenate([np.stack([np.ones(5), np.exp(1j*np.radians(ANG+PHI[o]))], 1) for o in os_]); return np.linalg.lstsq(X, np.concatenate(zs), rcond=None)[0]
            m = centro([Z[o] for o in objs], objs); Bm = np.array([centro([np.nanmean(np.nanmean(reamostra(M[o], r), 2), 1)@[1, 1j] for o in os_], os_) for os_ in (r.choice(objs, 10) for _ in range(1000))])
            print("   centro cm: fixo", m[0].round(2), q(Bm[:, 0].real), q(Bm[:, 0].imag), "camera (para a camera, lado)", m[1].round(2), q(Bm[:, 1].real), q(Bm[:, 1].imag))
            D = demos(); fo = np.array([np.linalg.lstsq(np.stack([np.ones(5), base(o, ANG)], 1), t, rcond=None)[0] for o, t in zip(objs, T)]); t0 = np.array([t[0] for t in T]); dt = np.array([td(D[o]) for o in objs])
            for n, x in (("mancha em 0 grau", t0), ("parte fixa por objeto", fo[:, 0])):
                sim = lambda a, b: float(np.real(np.conj(a)*b).sum()/np.sqrt((abs(a)**2).sum()*(abs(b)**2).sum())); ob = sim(x, dt); N = [sim(x, dt[r.permutation(10)]) for _ in range(5000)]
                print("   demos x", n, "similaridade", round(ob, 2), "p (trocando objetos)", round((1+sum(np.array(N) >= ob))/5001, 3), "eixo medio", eixo(x.mean()))
            if nome == "fechamento": print("   demos eixo por objeto", {o: (eixo(td(D[o])), round(abs(td(D[o])), 2)) for o in objs}, "medio", eixo(dt.mean()), "forca", round(abs(dt.mean()), 2)); print("   modelo eixo em 0", {o: (eixo(t[0]), round(abs(t[0]), 2)) for o, t in zip(objs, T)})
    if parte == "modelos":      # ajusta em um treino, preve o outro
        for nome in ("fechamento", "inicial"):
            T = {s: np.load(f"runs/partes/T_{s}_{nome}.npy") for s in (42, 43)}; dt = np.array([td(demos()[o]) for o in objs])
            for a, b in ((42, 43), (43, 42)):
                X = T[a]; Y = T[b]; W = np.array([base(o, ANG) for o in objs]); e = {}
                e["fixa"] = np.repeat(X.mean(1)[:, None], 5, 1); e["camera"] = (X/W).mean(1)[:, None]*W; bb = giro(X, ANG); w = np.exp(2j*np.radians(bb*ANG)); e[f"giro {bb:.2f}"] = (X/w).mean(1)[:, None]*w
                f, g = mistura(X, objs, ANG); e["mistura comum (4 numeros)"] = f+g*W
                e["mistura por objeto"] = np.array([np.stack([np.ones(5), W[i]], 1)@np.linalg.lstsq(np.stack([np.ones(5), W[i]], 1), X[i], rcond=None)[0] for i in range(10)])
                e["demos + camera"] = (lambda Xd: (Xd@np.linalg.lstsq(Xd, X.ravel(), rcond=None)[0]).reshape(10, 5))(np.stack([np.repeat(dt, 5), W.ravel()], 1)); e["copiar o outro treino"] = X; e["redonda"] = 0*X
                print(nome, a, "->", b, {k: round(float((abs(Y-v)**2).sum()/(abs(Y)**2).sum()), 3) for k, v in e.items()})
    if parte == "tempo":        # quando o giro aparece: mao - alvo inicial, k passos antes de fechar
        for s in (42, 43):
            K = [40, 30, 20, 15, 10, 5, 0]; M = {}
            for o in objs:
                R = ler(pasta(o, s)); L = {x["id"]: np.load(f"{pasta(o, s)}/passos/{x['id']}.npy")[:, :3] for x in R}
                for k in K: M[o, k] = cubo(R, v=lambda x: (L[x["id"]][x["t"]-k, :2]-np.array(x["alvo_inicial"][:2]))*100 if x["t"] >= k else [np.nan, np.nan])
            for k in K:
                T = [tens(M[o, k]) for o in objs]; f, g = mistura(T, objs, ANG); B = [(giro([tens(reamostra(M[o, k], r)) for o in os_], ANG)) for os_ in (r.choice(objs, 10) for _ in range(300))]
                sd = np.mean([np.sqrt(np.nanmean(np.nanvar(M[o, k][0], axis=1).sum(-1))) for o in objs]); print(s, "passos antes", k, "giro", round(giro(T, ANG), 2), q(B), "|f|", round(abs(f), 2), "g", g.round(2), "espalhamento cm", round(float(sd), 2))
    if parte == "poder":        # precisao esperada para o modelo de uma vista, com 0, +-15 ou 0, +-5, +-15
        for s in (42, 43):
            M = {o: cubo(ler(pasta(o, s), atual=True)) for o in objs}
            for a in ([0, 1, 2, 3, 4], [0, 2, 3]):
                B = [giro([tens(reamostra(M[o][a], r)) for o in os_], ANG[a]) for os_ in (r.choice(objs, 10) for _ in range(1000))]; print(s, ANG[a], "giro", round(giro([tens(M[o][a]) for o in objs], ANG[a]), 2), q(B), "dp", round(float(np.std(B)), 2))
        U = ler("runs/fase2/2_giro_uma", atual=True); print("uma soup:", {a: (sum(x["ok"] for x in U if x["angulo"] == a), round(float(np.mean([x["pegou"] for x in U if x["angulo"] == a])), 2)) for a in sorted({x["angulo"] for x in U})})
