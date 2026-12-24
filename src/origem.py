"""Experimento de origem do giro: 10 objetos, 2 lugares, mesma grade. uso: python src/origem.py [--atual|--comando] [--s43]"""
import sys, json, itertools, numpy as np, analise as A
from resumir import ler, inclinacao
ANG = [0, -30, -15, 15, 30]
LUGAR = dict(A=("alphabet_soup", "butter", "ketchup", "milk", "chocolate_pudding"), B=("tomato_sauce", "cream_cheese", "salad_dressing", "bbq_sauce", "orange_juice"))
def pasta(o):
    if "--s43" in sys.argv: return "runs/robustez/3_s43_tomato_sauce" if o == "tomato_sauce" else f"runs/origem_s43/{o}"
    return f"runs/robustez/1_{o}" if o in ("tomato_sauce", "cream_cheese") else f"runs/origem/{o}"
def tensor(e, pos):
    C, _ = A.cov_pool(e, pos); return ((C[0, 0]-C[1, 1])+2j*C[0, 1])/np.trace(C)      # angulo dobrado; tamanho = quanto e alongada
def ajuste(V, grade=np.linspace(-2, 3, 501)):
    """V: {objeto: {angulo: tensor}}. Giro b comum, eixo livre por objeto; mancha redonda pesa pouco."""
    s = sum(np.abs(sum(v*np.exp(-2j*np.radians(grade*a)) for a, v in o.items())) for o in V.values()); return float(grade[np.argmax(s)])
def permutacao(a, b):
    x = np.array([*a, *b]); n = len(a); d = np.mean(a)-np.mean(b)
    D = [x[list(c)].mean()-np.delete(x, list(c)).mean() for c in itertools.combinations(range(len(x)), n)]; return float(d), float(np.mean(np.abs(D) >= abs(d)-1e-12))
def boot_tensor(R, objs, n=1000, seed=0):
    r = np.random.default_rng(seed); out = []
    M = {}
    for o in objs:
        m = np.full((5, 9, 16, 2), np.nan)
        for x in R[o]:
            if x["ok"]: m[ANG.index(x["angulo"]), x["pos"], x["pose"]] = x["e"]
        M[o] = m
    P = np.repeat(np.arange(9), 16)
    for _ in range(n):
        V = {}
        for i, o in enumerate(r.choice(objs, len(objs))):
            ip = r.integers(9, size=9); iq = r.integers(16, size=(9, 16)); m = M[o][:, ip[:, None], iq].reshape(5, -1, 2); V[i] = {}
            for k, a in enumerate(ANG):
                ok = ~np.isnan(m[k, :, 0]); V[i][a] = tensor(m[k][ok], P[ok])
        out.append(ajuste(V))
    return np.percentile(out, [2.5, 97.5]).round(2).tolist()
def tensores(R, o): return {a: tensor(np.array([x["e"] for x in R[o] if x["ok"] and x["angulo"] == a]), np.array([x["pos"] for x in R[o] if x["ok"] and x["angulo"] == a])) for a in ANG}
if __name__ == "__main__":
    kw = dict(minimo=1 if "--comando" in sys.argv else 5, atual="--atual" in sys.argv); objs = [*LUGAR["A"], *LUGAR["B"]]; R = {o: ler(pasta(o), **kw) for o in objs}; S = {}; LIMPO = None
    if kw["atual"]:
        I = {o: ler(pasta(o)) for o in objs}; LIMPO = {o: [dict(x, ok=x["ok"] and y["ok"] and bool(np.linalg.norm(x["e"]-y["e"]) < .5)) for x, y in zip(R[o], I[o])] for o in objs}
    for l, os_ in LUGAR.items():
        for o in os_:
            i = inclinacao(R[o], ANG); S[o] = i.get("inclinacao"); t = tensores(R, o)
            print(l, o, json.dumps(i), "pegou0", round(np.mean([x["pegou"] for x in R[o] if x["angulo"] == 0]), 2), "along", {a: round(A.eixo(A.cov_pool(np.array([x["e"] for x in R[o] if x["ok"] and x["angulo"] == a]), np.array([x["pos"] for x in R[o] if x["ok"] and x["angulo"] == a]))[0])[0], 2) for a in ANG})
    a, b = [[S[o] for o in LUGAR[l] if S[o] is not None] for l in "AB"]; print("sem empurrao >0,5 cm, tensor", ajuste({o: tensores(LIMPO, o) for o in objs}), boot_tensor(LIMPO, objs)) if LIMPO else None; print("medias por lugar", np.mean(a).round(2), np.mean(b).round(2), "dif, p exato", permutacao(a, b))
    velhos = ("alphabet_soup", "butter", "tomato_sauce", "cream_cheese"); print("so os 6 ineditos (menor p possivel 0,10)", permutacao(*[[S[o] for o in LUGAR[l] if o not in velhos and S[o] is not None] for l in "AB"]))
    x = np.array(a+b); r = np.random.default_rng(0); print("media dos objetos", x.mean().round(2), np.percentile(r.choice(x, (10000, len(x))).mean(1), [2.5, 97.5]).round(2))
    for n, os_ in (("todos", objs), ("A", LUGAR["A"]), ("B", LUGAR["B"])): print("tensor", n, round(ajuste({o: tensores(R, o) for o in os_}), 2), boot_tensor(R, list(os_)))
    if not kw["atual"] and "--s43" not in sys.argv:
        for o, p in (("alphabet_soup", "runs/fase2/2_giro_varias"), ("butter", "runs/robustez/1_butter")): print("grade", o, "5cm", inclinacao(ler(p, **kw), ANG)["inclinacao"], "2.5cm", S[o])
