"""Experimento 6 (sala de estar), analise escrita antes dos dados. uso: python src/exp6.py [--fechamento] [--so-original]
Mesma medida dos experimentos 2 a 5: t = f + g*exp(2i*direcao da camera), 2 cm acima do fechamento, alvo parado. Compara com os MESMOS 5 objetos na cena original (sementes 42 e 43)."""
import sys, numpy as np, partes as P, experimentos as E
from sala import OBJ, ALVOS_SALA, CAM_SALA
from resumir import ler
fech, so = "--fechamento" in sys.argv, "--so-original" in sys.argv; A5 = E.A5
PHI = {"sala": {o: np.degrees(np.arctan2(*(CAM_SALA[:2]-ALVOS_SALA[o])[::-1])) for o in OBJ}, "original": {o: P.PHI[o] for o in OBJ}}
def carrega(f):
    E.objs = OBJ; return E.carrega(f, A5, fech)
def ajuste(T, os_, phi):
    B = [np.exp(2j*np.radians(np.array(A5, float)+phi[o])) for o in os_]; X = np.concatenate([np.stack([np.ones(5), b], 1) for b in B]); y = np.concatenate(T); k = np.isfinite(y); return np.linalg.lstsq(X[k], y[k], rcond=None)[0]
def gir(T): T = np.array(T); k = np.isfinite(T).all(0); return P.giro(T[:, k], np.array(A5, float)[k]) if k.sum() > 1 else np.nan
if __name__ == "__main__":
    np.seterr(all="ignore"); M = {"varias s42": (carrega(E.v42), PHI["original"]), "varias s43": (carrega(E.v43), PHI["original"])}
    if not so: M["sala"] = (carrega(lambda o: f"runs/exp6_sala/{o}"), PHI["sala"])
    def med(D, os_, phi): T = [P.tens(m) for m in D]; f, g = ajuste(T, os_, phi); return [g.real, g.imag, f.real, f.imag, gir(T)]
    pt = {n: np.array(med([m[o] for o in OBJ], OBJ, phi)) for n, (m, phi) in M.items()}; r = np.random.default_rng(0); B = {n: [] for n in M}
    for _ in range(2000):
        os_ = r.choice(OBJ, 5); I = [(r.integers(9, size=9)[:, None], r.integers(16, size=(9, 16))) for _ in os_]
        for n, (m, phi) in M.items(): B[n].append(med([m[o][:, i, j] for o, (i, j) in zip(os_, I)], os_, phi))
    B = {n: np.array(b) for n, b in B.items()}; lab = ["g linha de visao", "g de lado", "f x", "f y", "giro comum"]
    for n, (m, phi) in M.items():
        print(n, "|", " | ".join(f"{l} {pt[n][k]:.2f} {P.q(B[n][:, k])}" for k, l in enumerate(lab)), "| |f|", round(abs(complex(*pt[n][2:4])), 2), "eixo f", P.eixo(complex(*pt[n][2:4])))
        T = {o: P.tens(m[o]) for o in OBJ}; print("   g por objeto", {o: round(float(ajuste([T[o]], [o], phi)[1].real), 2) for o in OBJ}, "| desvio total cm", round(float(np.mean([np.sqrt(np.nanvar(m[o], axis=2).sum(-1).mean()) for o in OBJ])), 2))
    if not so:
        for n in ("varias s42", "varias s43"): print(f"  sala - {n} |", " | ".join(f"{l} {pt['sala'][k]-pt[n][k]:.2f} IC{c} {np.percentile(B['sala'][:, k]-B[n][:, k], [(100-c)/2, 100-(100-c)/2]).round(2).tolist()}" for k, l, c in ((0, lab[0], 95), (2, lab[2], 97.5), (3, lab[3], 97.5))))
        g = B["sala"][:, 0]; T = {o: P.tens(M["sala"][0][o]) for o in OBJ}; k = sum(ajuste([T[o]], [o], PHI["sala"])[1].real > 0 for o in OBJ)
        print("CRITERIO:", "ATINGIDO" if np.percentile(g, 2.5) > 0 and k >= 4 else "NAO DEMONSTRADO", "| objetos com g > 0:", k, "de 5")
