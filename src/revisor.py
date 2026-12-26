"""Exploratorio (26/12, depois de ver os dados): confere as criticas da revisao simulada. So CPU. uso: python src/revisor.py eixo|validos|modelos|cm2"""
import sys, numpy as np; parte = sys.argv[1]; sys.argv = ["x"]
from experimentos import *
np.seterr(all="ignore"); S = {"A": v42, "B": v43}; r = np.random.default_rng(0); N45 = [45, -45]
dif = lambda a, b: (a-b+90) % 180-90
if parte == "eixo":
    for s, v in S.items():
        M = carrega(v, A5, False); F = {o: np.linalg.lstsq(np.stack([np.ones(5), base(o, A5)], 1), tens(M[o]), rcond=None)[0][0] for o in objs}
        L = {o: dict(camera0=PHI[o], robo=np.degrees(np.arctan2(*(ALVOS[o]-[-.6, 0])[::-1])), mao0=np.degrees(np.arctan2(*(ALVOS[o]-[-.148, 0])[::-1]))) for o in objs}
        print(s, "f por objeto (eixo, forca)", {o: (round(float(np.degrees(np.angle(F[o]))/2)), round(abs(F[o]), 2)) for o in objs})
        for k in ("camera0", "robo", "mao0"): # projecao de f no eixo candidato (como g): 1 parte real e 1 de lado
            z = np.array([F[o]*np.exp(-2j*np.radians(L[o][k])) for o in objs]); b = [z[r.integers(10, size=10)].mean() for _ in range(4000)]
            print("  ", k, "| ao longo %.2f %s | de lado %.2f %s | eixo medio fora %.0f graus" % (z.real.mean(), q(np.real(b)), z.imag.mean(), q(np.imag(b)), np.degrees(np.angle(z.mean()))/2), {o: round(L[o][k]) for o in ("butter", "orange_juice")})
if parte == "validos":
    for s, v in {**S, "duas": lambda o: f"runs/exp4_duas/{o}", "uma": lambda o: f"runs/exp2_uma/{o}"}.items():
        M = carrega(v, A5, False); n = np.array([(~np.isnan(M[o][..., 0])).sum((1, 2)) for o in objs]); print(s, "validos na medida, % por angulo", dict(zip(A5, (n.mean(0)/1.44).round(0))), "min", n.min())
        if s == "uma": continue
        C = {}
        for o in objs: k = np.isnan(M[o][..., 0]).any(0); m = M[o].copy(); m[:, k] = np.nan; C[o] = m
        for nome, X in (("todos", M), ("so validos em todas as vistas", C)):
            T = [tens(X[o]) for o in objs]; f, g = fg(T, objs, A5); print("  ", nome, "g %.2f lado %.2f |f| %.2f giro %.2f" % (g.real, g.imag, abs(f), giro(np.array(T), np.array(A5, float))), "n medio", round(np.mean([(~np.isnan(X[o][0, ..., 0])).sum() for o in objs])))
if parte == "modelos":
    W5 = np.array([base(o, A5) for o in objs]); W2 = np.array([base(o, N45) for o in objs]); a5, a2 = np.array(A5, float), np.array(N45, float)
    def preve(X, k, b=None):
        S5, S2 = W5[k], W2[k]; F = np.array([np.linalg.lstsq(np.stack([np.ones(5), w], 1), x, rcond=None)[0] for w, x in zip(S5, X)]); b = giro(X, a5); Z = X/np.exp(2j*np.radians(b*a5)); R2 = np.exp(2j*np.radians(b*a2)); m = Z.mean(1)
        p = {"duas partes": F[:, :1]+F[:, 1:]*S2, "giro unico": m[:, None]*R2, "so mesa": np.repeat(X.mean(1)[:, None], 2, 1), "so camera": (X/S5).mean(1)[:, None]*S2}
        for nome, h in (("giro, forca linear em |ang|", lambda a: abs(a)/30), ("giro, forca quadratica", lambda a: (a/30)**2)):   # forca = 1+c*h, c comum aos objetos
            H = h(a5); melhor = min(np.linspace(-.8, .4, 121), key=lambda c: sum(abs(z-(np.vdot(1+c*H, z)/np.sum((1+c*H)**2))*(1+c*H))@abs(z-(np.vdot(1+c*H, z)/np.sum((1+c*H)**2))*(1+c*H)) for z in Z)); w = 1+melhor*H; p[nome] = (Z@w/np.sum(w**2))[:, None]*R2*(1+melhor*h(a2))
        fc, gc = np.linalg.lstsq(np.stack([np.ones(X.size), S5.ravel()], 1), X.ravel(), rcond=None)[0]; p["duas partes, f e g comuns"] = fc+gc*S2; return p
    er = lambda p, y: float((abs(p-y)**2).sum()/(abs(y)**2).sum())
    for s, v in S.items():
        M = carrega(v, A5, False); K = carrega(lambda o: f"runs/exp1_45/s{42 if s == 'A' else 43}/{o}", N45, False); X = np.array([tens(M[o]) for o in objs]); Y = np.array([tens(K[o]) for o in objs]); P0 = preve(X, np.arange(10)); D = []
        for _ in range(300):
            k = r.integers(10, size=10); x, y = [], []
            for i in k: a, b = r.integers(9, size=9)[:, None], r.integers(16, size=(9, 16)); x.append(tens(M[objs[i]][:, a, b])); y.append(tens(K[objs[i]][:, a, b]))
            p = preve(np.array(x), k); D.append([er(p["duas partes"], np.array(y))-er(p[n], np.array(y)) for n in P0])
        D = np.array(D); [print(s, n, "erro %.3f" % er(P0[n], Y), "| duas partes menos este", q(D[:, i])) for i, n in enumerate(P0)]
if parte == "cm2":
    for s, v in {**S, "duas": lambda o: f"runs/exp4_duas/{o}"}.items():
        M = carrega(v, A5, False); tr = np.array([np.nanvar(M[o], axis=2, ddof=1).sum(-1).mean(1) for o in objs]); T = np.array([tens(M[o]) for o in objs])*tr; f, g = fg(list(T), objs, A5)
        B = []
        for _ in range(1000):
            k = r.integers(10, size=10); B.append(fg(list(T[k]), [objs[i] for i in k], A5))
        B = np.array(B); print(s, "cm2: camera %.2f %s | mesa %.2f %s | total %.2f" % (g.real, q(B[:, 1].real), abs(f), q(abs(B[:, 0])), tr.mean()))
