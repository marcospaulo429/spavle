"""Experimento 3: escolhe 25 de 50 demos por objeto em dois conjuntos com o MESMO tamanho de mancha e formas diferentes.
redonda: sem direcao. comprida: mesma direcao e forca de todas as demos. Casados em espalhamento, erro medio e duracao, no fechamento e 2 cm acima.
Grava dados/fase2/selecao_demos.json. So CPU."""
import json, glob, h5py, numpy as np
from partes import objs, td, eixo
r = np.random.default_rng(3); SAI = {}
for i in range(10):
    J = json.load(open(f"dados/fase2/{i}.json")); o = J["objeto"]; z = np.load(f"dados/fase2/{i}.npz"); F = z["fechos"]; U = np.unique(z["demo"]); assert len(F) == len(U) == 50
    f = h5py.File(glob.glob(f"dados/libero/libero_object/pick_up_the_{o}_and*.hdf5")[0])["data"]; E0 = (F[:, :2]-F[:, 3:5])*100; E2 = E0.copy(); n = np.array([(z["demo"] == u).sum() for u in U], float)
    for k, u in enumerate(U):
        p = f[f"demo_{u}/obs/ee_pos"][()]; t = int(np.argmin(np.linalg.norm(p-F[k, :3], axis=1))); assert np.linalg.norm(p[t]-F[k, :3]) < 1e-4
        c = np.flatnonzero(p[:t+1, 2] >= p[t, 2]+.02)
        if len(c): E2[k] = (p[c[-1], :2]-F[k, 3:5])*100
    tr = lambda s: np.array([np.trace(np.cov(e[s].T)) for e in (E0, E2)]); tt = lambda s: np.array([td(e[s]) for e in (E0, E2)]); med = lambda s: np.concatenate([e[s].mean(0)-e.mean(0) for e in (E0, E2)])
    cheio = tt(range(50))
    def busca(custo):
        melhor = None
        for _ in range(6):
            I = r.permutation(50); s, fo = list(I[:25]), list(I[25:]); c = custo(s)
            for _ in range(2500):
                a, b = r.integers(25, size=2); s[a], fo[b] = fo[b], s[a]; k = custo(s)
                if k < c: c = k
                else: s[a], fo[b] = fo[b], s[a]
            if melhor is None or c < melhor[0]: melhor = (c, sorted(s))
        return melhor[1]
    extra = lambda s: .3*np.abs(med(s)).sum()+.5*abs(np.log(n[s].mean()/n.mean()))
    red = busca(lambda s: np.abs(tt(s)).sum()+extra(s)); a = tr(red); com = busca(lambda s: np.abs(tt(s)-cheio).sum()+np.abs(np.log(tr(s)/a)).sum()+extra(s))
    SAI[o] = dict(redonda=U[red].tolist(), comprida=U[com].tolist())
    print(o, "| todas", [(eixo(x), round(abs(x), 2)) for x in cheio], tr(range(50)).round(2), *[f"| {m} {[(eixo(x), round(abs(x), 2)) for x in tt(s)]} traco {tr(s).round(2)} passos {n[s].sum():.0f}" for m, s in (("RED", red), ("COM", com))], "| comuns", len(set(red) & set(com)))
json.dump(SAI, open("dados/fase2/selecao_demos.json", "w"))
