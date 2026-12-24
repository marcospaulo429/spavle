"""Verificacoes da confirmacao (semente 43): completude, controle nulo, um objeto por vez, soup a 5 cm. uso: python src/conferir_confirmacao.py PARTE [--s43]"""
import sys, json, collections, numpy as np
from resumir import ler, inclinacao
from origem import *
parte = sys.argv[1]; objs = [*LUGAR["A"], *LUGAR["B"]]
if parte == "completo":
    for o in objs:
        L = [json.loads(l) for l in open(f"{pasta(o)}/episodios.jsonl")]; R = ler(pasta(o), atual=True)
        print(o, "linhas", len(L), "unicas", len({(x["angulo"], x["pos"], x["pose"]) for x in R}), "validos por angulo", [sum(x["ok"] for x in R if x["angulo"] == a) for a in ANG], "pegou", [round(np.mean([x["pegou"] for x in R if x["angulo"] == a]), 2) for a in ANG])
    print(json.dumps({k: v for k, v in L[0].items() if not isinstance(v, (list, dict))})[:600])
if parte == "soup5":
    for n, k in (("inicial", {}), ("fechamento", dict(atual=True)), ("comando", dict(minimo=1))):
        R = ler("runs/robustez/3_s43_alphabet_soup", **k); print(n, inclinacao(R, ANG), "tensor", ajuste({0: tensores({0: R}, 0)}))
if parte in ("nulo", "loo"):
    R = {o: ler(pasta(o), atual=True) for o in objs}; T = {o: tensores(R, o) for o in objs}; obs = ajuste(T)
    G = np.linspace(-2, 3, 501)
    def forca(V): return float(np.max(sum(np.abs(sum(v*np.exp(-2j*np.radians(G*a)) for a, v in o.items())) for o in V.values())))
    if parte == "loo": print("sem cada objeto", {o: round(ajuste({p: T[p] for p in objs if p != o}), 2) for o in objs}, "| por objeto", {o: round(ajuste({o: T[o]}), 2) for o in objs})
    else:   # embaralha qual camera gerou cada mancha, dentro de cada objeto
        r = np.random.default_rng(0); N = []; F = []
        for _ in range(2000):
            V = {o: dict(zip(ANG, [T[o][a] for a in r.permutation(ANG)])) for o in objs}; N.append(ajuste(V)); F.append(forca(V))
        print("obs", round(obs, 2), "forca", round(forca(T), 3), "nulo b: mediana e 95%", np.percentile(N, [2.5, 50, 97.5]).round(2), "p(forca)", (1+sum(f >= forca(T) for f in F))/2001)
