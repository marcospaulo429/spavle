"""Verificacoes do experimento 2, exploratorias (feitas depois de ver o resultado): amostras por angulo na medida principal, tamanho do erro e sensibilidade a angulos com poucas amostras."""
from experimentos import *
np.seterr(all="ignore"); print("objeto | n na medida (0,-30,-15,15,30) | fechamentos validos"); C = {}; F = {}
for o in objs:
    d = f"runs/exp2_uma/{o}"; R = ler(d, atual=True); C[o] = cubo(R, A5, antes(d, R)); F[o] = cubo(R, A5); n = (~np.isnan(C[o][..., 0])).sum((1, 2)); k = [sum(x["ok"] for x in R if x["angulo"] == a) for a in A5]; C[o][np.array(k) < 100] = np.nan
    print(o, n.tolist(), k, "| erro medio cm", np.nanmean(np.nanmean(C[o], 2), 1).round(1).tolist())
sd = lambda M: [np.round(np.sqrt(np.nanmean([np.nanvar(M[o][i], axis=1).sum(-1).mean() for o in objs])), 2) for i in range(5)]
print("espalhamento cm uma:", sd(C), "varias s42:", sd({o: cubo(ler(v42(o), atual=True), A5, antes(v42(o), ler(v42(o), atual=True))) for o in objs}))
r = np.random.default_rng(0)
def ic(M, angs, minimo, nome):
    M = {o: M[o][[A5.index(a) for a in angs]].copy() for o in objs}; usados = 0
    for o in objs:
        n = (~np.isnan(M[o][..., 0])).sum((1, 2)); M[o][n < minimo] = np.nan; usados += (n >= minimo).sum()
    f, g = fg([tens(M[o]) for o in objs], objs, angs); B = []
    for _ in range(1000): os_ = r.choice(objs, 10); B.append(fg([tens(reamostra(M[o], r)) for o in os_], os_, angs))
    g_ = np.array(B)[:, 1]; print(f"{nome} min {minimo}: condicoes {usados}/{10*len(angs)} g {g:.2f} linha {q(g_.real)} lado {q(g_.imag)} |f| {abs(f):.2f}")
for m in (1, 50, 72, 100): ic(C, A5, m, "2 cm acima")
ic(C, [0, -15, 15], 50, "2 cm acima, so ate 15"); ic(F, A5, 100, "fechamento")
