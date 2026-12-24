"""Verificacoes exploratorias (depois dos dados) do experimento de origem."""
import json, sys, numpy as np, analise as A
from scipy.spatial.transform import Rotation as Rot
from resumir import ler, inclinacao
from origem import *
objs = [*LUGAR["A"], *LUGAR["B"]]; R = {o: ler(pasta(o)) for o in objs}; RA = {o: ler(pasta(o), atual=True) for o in objs}
print("objeto | along 0 [ic] | min along nos 5 angulos | giro da garra por grau (e desvio-padrao do yaw) | empurrao mediano e fracao >0.5cm em 0 e 30")
for o in objs:
    e = {(x["pos"], x["pose"]): x["e"] for x in R[o] if x["ok"] and x["angulo"] == 0}; ic = np.percentile(A.boot([e], 3000)[:, 0, 0], [2.5, 97.5]).round(2)
    al = {a: 1/1 for a in ANG}
    for a in ANG: al[a] = A.eixo(A.cov_pool(np.array([x["e"] for x in R[o] if x["ok"] and x["angulo"] == a]), np.array([x["pos"] for x in R[o] if x["ok"] and x["angulo"] == a]))[0])[0]
    Y = {a: [] for a in ANG}
    for x in R[o]:
        if x["ok"]:
            q = np.load(f"{pasta(o)}/passos/{x['id']}.npy")[x["t"], 3:7]; m = Rot.from_quat(q).as_matrix(); Y[x["angulo"]].append(np.degrees(np.arctan2(m[1, 1], m[0, 1])) % 180)
    z = [np.exp(2j*np.radians(Y[a])).mean() for a in ANG]; my = np.degrees(np.angle(z))/2; d = A.dif_eixo(my, my[0]); xc = np.array(ANG, float)
    p = {a: np.array([np.linalg.norm(x["e"]-y["e"]) for x, y in zip(R[o], RA[o]) if x["ok"] and x["angulo"] == a]) for a in (0, 30)}
    print(o, round(al[0], 2), ic, "| min", round(min(al.values()), 2), "| garra", round(float(d@xc/(xc@xc)), 3), "dp", round(float(np.degrees(np.sqrt(-2*np.log(abs(z[0])))/2)), 1), "eixo dos dedos em 0:", round(float(my[0] % 180), 0), "|", *[f"{np.median(v):.2f} {np.mean(v > .5):.2f}" for v in p.values()])
def sub(o, lim=.5):
    s = {x["id"] for x, y in zip(R[o], RA[o]) if x["ok"] and np.linalg.norm(x["e"]-y["e"]) < lim}; return [dict(r, ok=r["ok"] and r["id"] in s) for r in R[o]]
S = {o: sub(o) for o in objs}; print("sem empurrao: n", sum(r["ok"] for o in objs for r in S[o]), "de", sum(len(R[o]) for o in objs), "tensor", ajuste({o: tensores(S, o) for o in objs}), boot_tensor(S, objs))
for n, D in (("inicial", R), ("atual", RA)): print(n, "tirando um objeto por vez, tensor:", [round(ajuste({p: tensores(D, p) for p in objs if p != o}), 2) for o in objs])
D5 = {"alphabet_soup": ler("runs/fase2/2_giro_varias"), "butter": ler("runs/robustez/1_butter")}
print("tensor por objeto: inicial", {o: round(ajuste({o: tensores(R, o)}), 2) for o in objs}, "| 5cm", {o: round(ajuste({o: tensores(D5, o)}), 2) for o in D5}, "| atual", {o: round(ajuste({o: tensores(RA, o)}), 2) for o in objs})
