import numpy as np, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parents[1]/"src")); import analise as A
def gera(r, ang, along, np_=9, nq=16, s=.01):
    a = np.radians(ang); V = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    return {(p, q): V @ (r.normal(size=2)*[s*along, s]) for p in range(np_) for q in range(nq)}
def arr(c): return np.array(list(c.values())), np.array([k[0] for k in c])
def test_recupera_angulo():
    r = np.random.default_rng(1); e, p = arr(gera(r, 43, 3, nq=400)); l, a = A.eixo(A.cov_pool(e, p)[0])
    assert abs(l-3) < .15 and abs(A.dif_eixo(a, 43)) < 1.5
def test_redondo_dentro_do_nulo():
    r = np.random.default_rng(2); nul = np.percentile(A.nulo_redondo([16]*9, 1000), 99.9)
    assert A.eixo(A.cov_pool(*arr(gera(r, 0, 1)))[0])[0] < nul
def test_volta_180(): assert A.dif_eixo(179, 1) == -2
def test_treino():
    d = np.random.default_rng(0).normal(size=(50, 2)); assert np.allclose(A.parte_treino(-.7*d, d), (.7, 1))
def cobertura(n=150, giro=30, along=1.5):
    r = np.random.default_rng(3); ok = []; larg = []
    for _ in range(n):
        c = [gera(r, 13, along), gera(r, 13+giro, along)]; b = A.boot(c, 400, 1)
        pt = [A.eixo(A.cov_pool(*arr(x))[0])[1] for x in c]; d = A.dif_eixo(pt[1], pt[0])
        lo, hi = A.ic_eixo(b[:, 1, 1]-b[:, 0, 1], d); ok.append(lo <= giro <= hi); larg.append(hi-lo)
    return np.mean(ok), np.median(larg)
if __name__ == "__main__":
    al = float(sys.argv[1])
    print("along", al, "cobertura %.2f, largura mediana %.0f graus" % cobertura(along=al))
