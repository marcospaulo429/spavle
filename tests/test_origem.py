import sys, pathlib, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]/"src"))
from origem import *
def dados(b, along, seed, objs="abcde"):
    r = np.random.default_rng(seed); R = {}
    for o in objs:
        f = r.uniform(0, 180); R[o] = []
        for a in ANG:
            t = np.radians(f+b*a); M = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
            R[o] += [dict(angulo=a, pos=p, pose=q, ok=True, e=M@(r.normal(size=2)*[along, 1])) for p in range(9) for q in range(16)]
    return R
def test_recupera():
    for b in (0., .5, 1.):
        est = [ajuste({o: tensores(R, o) for o in R}) for R in (dados(b, 1.8, s) for s in range(20))]; assert abs(np.mean(est)-b) < .07 and np.std(est) < .2
def test_intervalo():
    c = []
    for s in range(12):
        R = dados(1., 1.8, s); lo, hi = boot_tensor(R, list(R), 100, s); c.append((lo <= 1 <= hi, lo > 0))
    assert np.mean(c, 0)[0] >= .8 and np.mean(c, 0)[1] >= .9
def test_permutacao():
    assert abs(permutacao([1, 1.1, .9, 1.2, .8], [0, .1, -.1, .2, -.2])[1]-2/252) < 1e-9
