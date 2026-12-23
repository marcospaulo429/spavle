import sys, pathlib, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]/"src"))
from resumir import inclinacao
def simular(coef, seed, along=2., angs=(0, 15, -15, 30, -30)):
    r = np.random.default_rng(seed); R = []
    for a in angs:
        t = np.radians(9+coef*a); M = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
        for p in range(9):
            for q in range(16): R.append(dict(angulo=a, pos=p, pose=q, ok=True, e=M@(r.normal(size=2)*[along, 1])))
    return R, angs
def test_inclinacao():
    for coef in (0., 1.):
        o = [inclinacao(*simular(coef, s), nboot=500) for s in range(20)]
        assert abs(np.mean([x["inclinacao"] for x in o])-coef) < .1
        assert np.mean([x["ic"][0] <= coef <= x["ic"][1] for x in o]) >= .85
        assert np.mean([x["ic"][0] <= 1-coef <= x["ic"][1] for x in o]) < .3
def test_angulo_invalido():
    R, angs = simular(1., 0); [r.update(ok=False) for r in R if r["angulo"] == 30 and r["pose"] > 5]
    assert 30 not in inclinacao(R, angs, nboot=100)["validos"]
