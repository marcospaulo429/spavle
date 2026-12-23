"""A mancha segue a linha mao-objeto? uso: python src/linha_mao.py [10|5] [--atual]"""
import sys, json, numpy as np
from resumir import ler, inclinacao, metricas
cm = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].isdigit() else "10"; at = "--atual" in sys.argv; R = []; xs = {}
for k, pasta in ((0, "fase2/2_giro_varias"), (1, f"robustez/2_mao_mais{cm}"), (-1, f"robustez/2_mao_menos{cm}")):
    r = [x for x in ler(f"runs/{pasta}", atual=at) if x["angulo"] == 0]; v = np.mean([np.subtract(x["alvo_inicial"][:2], x["mao_inicial"][:2]) for x in r], 0)
    xs[k] = float(np.degrees(np.arctan2(v[1], v[0]))); print(k, "linha", round(xs[k], 1), json.dumps(metricas(r)))
    for x in r: x["angulo"] = k
    R += r
print("inclinacao contra a linha", inclinacao(R, [0, 1, -1], xs=xs))
