"""Tabela de metricas de uma pasta de execucoes. uso: python src/resumir.py runs/<...> [--comando] [--atual]"""
import sys, json, pathlib, numpy as np, analise as A
def primeiro(g, minimo):
    f = g > 0; n = 0
    for t, x in enumerate(f):
        n = n+1 if x else 0
        if n == minimo: return t-minimo+1
    return None
def ler(pasta, minimo=5, atual=False, raio=.15):
    out = []
    for l in open(pathlib.Path(pasta)/"episodios.jsonl"):
        r = json.loads(l); a = np.load(pathlib.Path(pasta)/"passos"/f"{r['id']}.npy"); t = primeiro(a[:, 16], minimo)
        alvo = np.array(r["alvo_inicial"][:2]) if not atual else (a[t, 7:9] if t is not None else None)
        r["t"] = t; r["e"] = None if t is None else (a[t, :2]-alvo)*100; r["z"] = None if t is None else float(a[t, 2])
        r["ok"] = t is not None and np.linalg.norm(r["e"]) <= raio*100; out.append(r)
    return out
def metricas(R, nboot=10000):
    ok = [r for r in R if r["ok"]]; m = dict(n=len(R), pegou=round(float(np.mean([r.get("pegou", r["sucesso"]) for r in R])), 2), sem_fechar=sum(r["t"] is None for r in R), longe=sum(r["t"] is not None and not r["ok"] for r in R))
    if len(ok) < 10: return m
    e = np.array([r["e"] for r in ok]); p = np.array([r["pos"] for r in ok]); q = np.array([r["mao_inicial"][:2] for r in ok])*100; d = np.array([r["desl"] for r in ok])*100
    C, dv = A.cov_pool(e, p); al, ax = A.eixo(C); res, B, r2 = A.residuo_pose(e, p, q); al2, ax2 = A.eixo(res.T@res); g, pt = A.parte_treino(e, d)
    b = A.boot([{(r["pos"], r["pose"]): r["e"] for r in ok}], nboot)[:, 0]; nul = np.percentile(A.nulo_redondo(np.unique(p, return_counts=True)[1], 2000), 95)
    m.update(erro_medio_cm=e.mean(0).round(2).tolist(), dp_cm=np.sqrt(np.linalg.eigvalsh(C)[::-1]).round(2).tolist(), along=round(al, 2), along_ic=np.percentile(b[:, 0], [2.5, 97.5]).round(2).tolist(), nulo95=round(float(nul), 2),
             eixo=round(ax, 1), eixo_ic=np.round(A.ic_eixo(b[:, 1], ax), 1).tolist(), r2_pose=round(r2, 2), along_sem_pose=round(al2, 2), eixo_sem_pose=round(ax2, 1), g_treino=round(g, 2), parte_treino=round(pt, 2))
    return m
def giro(RA, RB, graus, nboot=10000):
    c = [{(r["pos"], r["pose"]): r["e"] for r in R if r["ok"]} for R in (RA, RB)]; k = set(c[0]) & set(c[1]); c = [{i: x[i] for i in sorted(k)} for x in c]
    ang = [A.eixo(A.cov_pool(np.array(list(x.values())), np.array([i[0] for i in x]))[0])[1] for x in c]; d = float(A.dif_eixo(ang[1], ang[0])); b = A.boot(c, nboot)
    ic = np.array(A.ic_eixo(b[:, 1, 1]-b[:, 0, 1], d)); return dict(pares=len(k), giro_graus=round(d, 1), coef=round(d/graus, 2), coef_ic=sorted((ic/graus).round(2).tolist()))
def inclinacao(R, angs, minimo=100, nboot=10000, xs=None):
    """Medida principal da Fase 2: inclinacao do eixo (relativo a 0 grau) no angulo da camera, so com angulos validos."""
    val = [a for a in angs if sum(r["ok"] for r in R if r["angulo"] == a) >= minimo]
    if 0 not in val or len(val) < 2: return dict(validos=val)
    val = [0]+[a for a in val if a]; c = [{(r["pos"], r["pose"]): r["e"] for r in R if r["ok"] and r["angulo"] == a} for a in val]
    k = set.intersection(*map(set, c)); c = [{i: x[i] for i in sorted(k)} for x in c]; x = np.array([xs[a] for a in val] if xs else val, float); xc = x-x.mean()
    ang = np.array([A.eixo(A.cov_pool(np.array(list(y.values())), np.array([i[0] for i in y]))[0])[1] for y in c]); d = A.dif_eixo(ang, ang[0])
    b = A.boot(c, nboot)[:, :, 1]; db = d + A.dif_eixo(b-b[:, :1], d); i = db@xc/(xc@xc)
    return dict(validos=val, pares=len(k), eixo_rel=d.round(1).tolist(), inclinacao=round(float(d@xc/(xc@xc)), 2), ic=np.percentile(i, [2.5, 97.5]).round(2).tolist())
if __name__ == "__main__":
    R = ler(sys.argv[1], 1 if "--comando" in sys.argv else 5, "--atual" in sys.argv); angs = sorted({r["angulo"] for r in R}, key=lambda x: (x is not None, x))
    for a in angs: print(a, json.dumps(metricas([r for r in R if r["angulo"] == a]), ensure_ascii=False))
    if 0 in angs:
        for a in angs:
            if a: print("giro", a, giro([r for r in R if r["angulo"] == 0], [r for r in R if r["angulo"] == a], a))
        print("inclinacao", json.dumps(inclinacao(R, angs)))
