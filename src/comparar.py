"""Diferenca de inclinacao entre dois modelos nos angulos comuns, bootstrap pareado (mesmas posicoes e poses).
uso: python src/comparar.py runs/A runs/B 0,-15,15 [--atual|--comando]"""
import sys, numpy as np, analise as A
from resumir import ler
angs = [int(a) for a in sys.argv[3].split(",")]; x = np.array(angs, float); xc = x-x.mean(); c = []
for P in sys.argv[1:3]:
    R = ler(P, 1 if "--comando" in sys.argv else 5, "--atual" in sys.argv); c += [{(r["pos"], r["pose"]): r["e"] for r in R if r["ok"] and r["angulo"] == a} for a in angs]
k = sorted(set.intersection(*map(set, c))); c = [{i: y[i] for i in k} for y in c]; n = len(angs); b = A.boot(c, 10000)[:, :, 1]; s = []; sb = []
for m in (0, 1):
    e = np.array([A.eixo(A.cov_pool(np.array(list(y.values())), np.array([i[0] for i in y]))[0])[1] for y in c[m*n:(m+1)*n]]); d = A.dif_eixo(e, e[0]); q = b[:, m*n:(m+1)*n]
    db = d+A.dif_eixo(q-q[:, :1], d); s.append(d@xc/(xc@xc)); sb.append(db@xc/(xc@xc))
ic = lambda v: np.percentile(v, [2.5, 97.5]).round(2).tolist()
print("pares", len(k), "A", round(s[0], 2), ic(sb[0]), "B", round(s[1], 2), ic(sb[1]), "A-B", round(s[0]-s[1], 2), ic(sb[0]-sb[1]))
