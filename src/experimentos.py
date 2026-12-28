"""Analise dos experimentos 1 a 4, escrita antes dos dados. uso: python src/experimentos.py 1|2|3|4 [--fechamento]
Medida: tensor da mancha 2 cm acima da altura de fechamento, alvo parado; t = f + g*exp(2i*direcao da camera). Bootstrap pareado: mesmos objetos, posicoes e poses nos modelos comparados."""
import sys, json, os, numpy as np
from partes import *
A5 = [0, -30, -15, 15, 30]
def antes(d, R, h=2):
    L = {x["id"]: np.load(f"{d}/passos/{x['id']}.npy") for x in R}
    def v(x):
        a = L[x["id"]]; i = np.flatnonzero(a[:x["t"]+1, 2] >= a[x["t"], 2]+h/100)
        return (a[i[-1], :2]-np.array(x["alvo_inicial"][:2]))*100 if len(i) and np.linalg.norm(a[i[-1], 7:9]-a[0, 7:9]) < .002 else [np.nan]*2
    return v
def carrega(f, angs, fech):
    """f(objeto) -> pasta. Angulo com menos de 100 fechamentos validos vira ausente."""
    out = {}; pegou = {}
    for o in objs:
        d = f(o); R = ler(d, atual=fech); M = cubo(R, angs) if fech else cubo(R, angs, antes(d, R)); n = [sum(x["ok"] for x in R if x["angulo"] == a) for a in angs]
        for i, k in enumerate(n):
            if k < 100: M[i] = np.nan; print("  angulo invalido:", d, angs[i], k)
        out[o] = M; pegou[o] = [np.mean([x["pegou"] for x in R if x["angulo"] == a]) for a in angs]
    print("  pegou por angulo", dict(zip(angs, np.mean(list(pegou.values()), 0).round(2))), "min n na medida", min((~np.isnan(m[..., 0])).sum((1, 2)).min() for m in out.values())); return out
def fg(T, os_, angs):
    X = np.concatenate([np.stack([np.ones(len(angs)), base(o, angs)], 1) for o in os_]); y = np.concatenate(T); k = np.isfinite(y); return np.linalg.lstsq(X[k], y[k], rcond=None)[0]
def compara(Ms, angs, u, n=2000):
    """Ms: {nome: cubos}. Devolve, por modelo e nas diferencas, g na linha de visao e f projetada na direcao u (fixa, de dados independentes)."""
    np.seterr(all="ignore"); r = np.random.default_rng(0); nomes = list(Ms)
    def med(D, os_): T = [tens(m) for m in D]; f, g = fg(T, os_, angs); k = np.isfinite(np.array(T)).all(0); return [g.real, float(np.real(f*np.conj(u))), g.imag, giro(np.array(T)[:, k], np.array(angs)[k]) if k.sum() > 1 else np.nan]
    P_ = np.array([med([Ms[m][o] for o in objs], objs) for m in nomes]); B = []
    for _ in range(n):
        os_ = r.choice(objs, 10); I = [(r.integers(9, size=9)[:, None], r.integers(16, size=(9, 16))) for _ in os_]; B.append([med([Ms[m][o][:, i, j] for o, (i, j) in zip(os_, I)], os_) for m in nomes])
    B = np.array(B); lab = ["g linha de visao", "f projetada", "g de lado", "giro comum"]
    for i, m in enumerate(nomes): print(m, "|", " | ".join(f"{l} {P_[i, k]:.2f} {q(B[:, i, k])}" for k, l in enumerate(lab)))
    for i in range(1, len(nomes)): print(f"  {nomes[i]} - {nomes[0]} |", " | ".join(f"{l} {P_[i, k]-P_[0, k]:.2f} {q(B[:, i, k]-B[:, 0, k])}" for k, l in enumerate(lab[:2])))
v42, v43 = (lambda o: pasta(o, 42)), (lambda o: pasta(o, 43))
if __name__ == "__main__":
    e = sys.argv[1]; fech = "--fechamento" in sys.argv; sys.argv = ["x"]
    if e == "1":
        r = np.random.default_rng(0); N = [45, -45]; W5 = np.array([base(o, A5) for o in objs]); W2 = np.array([base(o, N) for o in objs])
        def preve(X, k, b=None):      # X (10,5) ajusta; devolve previsoes em +-45
            S5, S2 = W5[k], W2[k]; f = np.array([np.linalg.lstsq(np.stack([np.ones(5), w], 1), x, rcond=None)[0] for w, x in zip(S5, X)]); b = giro(X, np.array(A5, float)); w5 = np.exp(2j*np.radians(b*np.array(A5))); w2 = np.exp(2j*np.radians(b*np.array(N)))
            return {"duas partes": f[:, :1]+f[:, 1:]*S2, "giro unico": (X/w5).mean(1)[:, None]*w2, "so camera": (X/S5).mean(1)[:, None]*S2, "so fixa": np.repeat(X.mean(1)[:, None], 2, 1)}
        for s, v in ((42, v42), (43, v43)):
            print("treino", s); M = carrega(v, A5, fech); K = carrega(lambda o: f"runs/exp1_45/s{s}/{o}", N, fech); X = np.array([tens(M[o]) for o in objs]); Y = np.array([tens(K[o]) for o in objs]); er = lambda p, y: float((abs(p-y)**2).sum()/(abs(y)**2).sum())
            print("  erro de previsao", {n: round(er(p, Y), 3) for n, p in preve(X, np.arange(10)).items()}); D = []
            for _ in range(1500):
                k = r.integers(10, size=10); x, y = [], []
                for i in k: ip, iq = r.integers(9, size=9)[:, None], r.integers(16, size=(9, 16)); x.append(tens(M[objs[i]][:, ip, iq])); y.append(tens(K[objs[i]][:, ip, iq]))
                p = preve(np.array(x), k); D.append(er(p["duas partes"], np.array(y))-er(p["giro unico"], np.array(y)))
            p = preve(X, np.arange(10)); print("  duas partes - giro unico:", q(D), "| forca media em +-45: observada", abs(Y).mean().round(3), "duas partes", abs(p["duas partes"]).mean().round(3), "giro unico", abs(p["giro unico"]).mean().round(3))
            f, g = fg(list(Y), objs, N); print("  so +-45: f", round(abs(f), 2), "g", g.round(2))
    else:
        M42, M43 = carrega(v42, A5, fech), carrega(v43, A5, fech); u = fg([tens(M42[o]) for o in objs]+[tens(M43[o]) for o in objs], objs*2, A5)[0]; u /= abs(u); print("direcao de f nos dois varias:", eixo(u))
        novo = {"2": {"uma vista": "exp2_uma"}, "3": {"demos compridas": "exp3_comprida", "demos redondas": "exp3_redonda"}, "4": {"duas cameras": "exp4_duas"}, "5": {"smolvla": "exp5_smolvla"}, "8": {"duas cameras s43": "exp8_duas_s43"}}[e]; N = {k: carrega(lambda o, p=p: f"runs/{p}/{o}", A5, fech) for k, p in novo.items()}
        compara(N if e == "3" else {"varias s42": M42, **N}, A5, u)
        if e != "3": compara({"varias s43": M43, **N}, A5, u)
