"""Descritivo, por objeto e com os dois varias (complementa experimentos.py 3): redonda - comprida nos objetos ja prontos. Mesma medida e mesma direcao u de experimentos.py; bootstrap com o numero de objetos disponivel."""
import sys, os, contextlib, io; sys.path.insert(0, "src")
from experimentos import *
import experimentos as X
np.seterr(all="ignore"); todos = list(objs); P4 = [o for o in todos if f"FIM comprida {o} " in open("runs/exp3_redonda/cadeia.log").read()]; print("objetos", P4)
for fech in (False, True):
    with contextlib.redirect_stdout(io.StringIO()): M42, M43 = carrega(v42, A5, fech), carrega(v43, A5, fech)
    u = fg([tens(M42[o]) for o in todos]+[tens(M43[o]) for o in todos], todos*2, A5)[0]; u /= abs(u); X.objs = P4
    print("== fechamento" if fech else "== 2 cm acima (principal)"); D = {n: carrega(lambda o, n=n: f"runs/exp3_{n}/{o}", A5, fech) for n in ("comprida", "redonda")}; X.objs = todos; D["varias s42"] = M42; D["varias s43"] = M43
    med = lambda T, os_: (lambda z: [float(np.real(z[0]*np.conj(u))), z[1].real])(fg(T, os_, A5)); r = np.random.default_rng(0); P_ = {n: med([tens(D[n][o]) for o in P4], P4) for n in D}; B = {n: [] for n in D}
    for _ in range(2000):
        os_ = r.choice(P4, len(P4)); I = [(r.integers(9, size=9)[:, None], r.integers(16, size=(9, 16))) for _ in os_]
        for n in D: B[n].append(med([tens(D[n][o][:, i, j]) for o, (i, j) in zip(os_, I)], os_))
    B = {n: np.array(b) for n, b in B.items()}
    for n in D: print(f"{n}: f {P_[n][0]:.2f} {q(B[n][:, 0])} g {P_[n][1]:.2f} {q(B[n][:, 1])}")
    d = B["redonda"]-B["comprida"]; print("redonda - comprida: f", round(P_["redonda"][0]-P_["comprida"][0], 2), q(d[:, 0]), "g", round(P_["redonda"][1]-P_["comprida"][1], 2), q(d[:, 1]))
    print("por objeto f (redonda, comprida):", {o: [round(med([tens(D[n][o])], [o])[0], 2) for n in ("redonda", "comprida")] for o in P4})
