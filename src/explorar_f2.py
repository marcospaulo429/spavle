"""Verificacoes exploratorias da Fase 2. uso: python src/explorar_f2.py runs/fase2/2_giro_<modo>"""
import sys, numpy as np, analise as A
from resumir import ler, inclinacao
P = sys.argv[1]; R = ler(P); RA = ler(P, atual=True); angs = sorted({r["angulo"] for r in R})
print("ang | azimute da camera (eixo) | eixo | dif | alvo empurrado antes de fechar: mediana cm, fracao >0.5cm")
for a in angs:
    r = [x for x in R if x["angulo"] == a]; ra = [x for x in RA if x["angulo"] == a]; ok = [x for x in r if x["ok"]]
    c = np.array(r[0]["cam_pos"][:2]); al = np.mean([np.array(x["alvo_inicial"][:2])-np.array(x["desl"]) for x in r], 0); az = np.degrees(np.arctan2(*(c-al)[::-1])) % 180
    ex = A.eixo(A.cov_pool(np.array([x["e"] for x in ok]), np.array([x["pos"] for x in ok]))[0])[1]
    m = np.array([np.linalg.norm(x["e"]-y["e"]) for x, y in zip(r, ra) if x["ok"]])
    print(a, round(az, 1), round(ex, 1), round(float(A.dif_eixo(ex, az)), 1), round(np.median(m), 2), round(np.mean(m > .5), 2))
for tirar in angs:
    if tirar: print("sem", tirar, inclinacao(R, [a for a in angs if a != tirar]))
print("tirando uma posicao:", [inclinacao([r for r in R if r["pos"] != p], angs, 80, 200)["inclinacao"] for p in range(9)])
lim = {(x["angulo"], x["id"]) for x, y in zip(R, RA) if x["ok"] and np.linalg.norm(x["e"]-y["e"]) < .5}
print("so sem empurrao (<0.5cm):", inclinacao([dict(r, ok=r["ok"] and (r["angulo"], r["id"]) in lim) for r in R], angs, 30))
