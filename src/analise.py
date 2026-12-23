"""Forma e direcao da mancha de erros. So le dados; nao roda simulacao."""
import numpy as np

def eixo(C):
    w, v = np.linalg.eigh(C); a = np.degrees(np.arctan2(v[1, -1], v[0, -1])) % 180
    return float(np.sqrt(w[-1]/max(w[0], 1e-15))), float(a)

def dif_eixo(a, b):
    """a-b para eixos, em [-90, 90)."""
    return (np.asarray(a) - b + 90) % 180 - 90

def cov_pool(e, pos):
    d = np.empty_like(e); u = np.unique(pos)
    for p in u: d[pos == p] = e[pos == p] - e[pos == p].mean(0)
    return d.T @ d / max(len(e) - len(u), 1), d

def parte_treino(e, desl):
    s = (desl**2).sum()
    if s == 0: return 0., 0.
    g = -(e*desl).sum()/s
    return float(g), float(g*g*s/(e**2).sum()) if g > 0 else 0.

def residuo_pose(e, pos, pose):
    _, d = cov_pool(e, pos); _, x = cov_pool(pose, pos)
    B, *_ = np.linalg.lstsq(x, d, rcond=None); r = d - x @ B
    return r, B.T, float(1 - (r**2).sum()/(d**2).sum())

def nulo_redondo(n_por_pos, n=4000, seed=0):
    r = np.random.default_rng(seed); pos = np.repeat(np.arange(len(n_por_pos)), n_por_pos)
    return np.array([eixo(cov_pool(r.normal(size=(len(pos), 2)), pos)[0])[0] for _ in range(n)])

def boot(conds, n=10000, seed=0):
    """conds: lista de dicts {(pos, pose): erro[2]}. Reamostragem pareada: posicoes, depois poses."""
    r = np.random.default_rng(seed); P = sorted({k[0] for c in conds for k in c}); Q = sorted({k[1] for c in conds for k in c})
    M = np.full((len(conds), len(P), len(Q), 2), np.nan)
    for i, c in enumerate(conds):
        for (p, q), e in c.items(): M[i, P.index(p), Q.index(q)] = e
    partes = []
    for ini in range(0, n, 500):                      # em blocos, para nao estourar memoria
        m = min(500, n - ini); ip = r.integers(len(P), size=(m, len(P))); iq = r.integers(len(Q), size=(m, len(P), len(Q)))
        X = M[:, ip[:, :, None], iq]                  # cond, boot, pos, pose, 2
        ok = ~np.isnan(X[..., 0]); k = ok.sum(-1)
        X0 = np.nan_to_num(X); d = (X0 - (X0.sum(3)/np.maximum(k, 1)[..., None])[..., None, :]) * ok[..., None]
        C = np.einsum("cbpqi,cbpqj->cbij", d, d) / np.maximum(k.sum(-1) - (k > 0).sum(-1), 1)[..., None, None]
        w, v = np.linalg.eigh(C)
        partes.append(np.stack([np.sqrt(w[..., 1]/np.maximum(w[..., 0], 1e-15)),
                                np.degrees(np.arctan2(v[..., 1, 1], v[..., 0, 1])) % 180], -1).swapaxes(0, 1))
    return np.concatenate(partes)

def ic_eixo(am, centro):
    return tuple(centro + np.percentile(dif_eixo(am, centro), [2.5, 97.5]))
