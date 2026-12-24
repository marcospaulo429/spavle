"""Exploratorio, so CPU: a parte fixa ja existe antes de a mao tocar o alvo? Mao - alvo inicial na ultima vez em que a mao passa por h cm acima da altura de fechamento.
So conta se o alvo ainda nao se mexeu 2 mm. Mesma medida nas demos. uso: python src/contato.py 42|43"""
import sys, json, glob, h5py, numpy as np
from partes import *
from scipy.spatial.transform import Rotation as Rot
s = int(sys.argv[1]); H = [0, 1, 2, 4, 6, 8]; r = np.random.default_rng(0); DE = {}; YD = {}
def cruza(z, t, h):
    i = np.flatnonzero(z[:t+1] >= z[t]+h/100) if h else np.array([t]); return int(i[-1]) if len(i) else None
for i in range(10):
    o = json.load(open(f"dados/fase2/{i}.json"))["objeto"]; F = np.load(f"dados/fase2/{i}.npz")["fechos"]; f = h5py.File(glob.glob(f"dados/libero/libero_object/pick_up_the_{o}_and*.hdf5")[0])["data"]; YD[o] = []
    for h in H: DE[o, h] = []
    for d in f:
        a = f[d]["actions"][:, 6]; j = np.flatnonzero((a[1:] > 0) & (a[:-1] <= 0)); st = f[d]["states"][()]; p = f[d]["obs/ee_pos"][()]
        if not len(j): continue
        t = j[0]+1; al = F[np.argmin(np.linalg.norm(F[:, :3]-p[t], axis=1)), 3:6]; c = int(np.argmin([np.abs(st[0][k:k+3]-al).sum() for k in range(st.shape[1]-3)])); assert np.abs(st[0][c:c+3]-al).max() < 5e-3, (o, d)
        YD[o].append(f[d]["obs/ee_ori"][t])
        for h in H:
            k = cruza(p[:, 2], t, h)
            if k is not None and np.linalg.norm(st[k][c:c+2]-st[0][c:c+2]) < (.002 if h else 9): DE[o, h].append((p[k, :2]-al[:2])*100)
R = {o: ler(pasta(o, s)) for o in objs}; L = {(o, x["id"]): np.load(f"{pasta(o, s)}/passos/{x['id']}.npy") for o in objs for x in R[o]}
dedo = []
for o in objs:
    for x in R[o]:
        if x["ok"] and x["angulo"] == 0: m = Rot.from_quat(L[o, x["id"]][x["t"], 3:7]).as_matrix(); dedo.append(np.exp(2j*np.arctan2(m[1, 1], m[0, 1])))
print(s, "eixo de abertura dos dedos em 0 grau:", eixo(np.mean(dedo)))
def sim(a, b): return float(np.real(np.conj(a)*b).sum()/np.sqrt((abs(a)**2).sum()*(abs(b)**2).sum()))
for h in H:
    M = {}; n = []
    for o in objs:
        def v(x):
            a = L[o, x["id"]]; k = cruza(a[:, 2], x["t"], h)
            return (a[k, :2]-np.array(x["alvo_inicial"][:2]))*100 if k is not None and np.linalg.norm(a[k, 7:9]-a[0, 7:9]) < (.002 if h else 9) else [np.nan]*2
        M[o] = cubo(R[o], v=v); n.append((~np.isnan(M[o][..., 0])).sum((1, 2)).min())
    T = np.array([tens(M[o]) for o in objs]); f, g = mistura(T, objs, ANG); os_ = [r.choice(objs, 10) for _ in range(400)]; TB = [[tens(reamostra(M[o], r)) for o in k] for k in os_]; B = np.array([mistura(t, k, ANG) for t, k in zip(TB, os_)]); b = [giro(t, ANG) for t in TB]
    fo = np.array([np.linalg.lstsq(np.stack([np.ones(5), base(o, ANG)], 1), t, rcond=None)[0][0] for o, t in zip(objs, T)]); dt = np.array([td(np.array(DE[o, h])) for o in objs]); ob = sim(fo, dt); ob0 = sim(T[:, 0], dt)
    perm = [np.concatenate([r.permutation(5), 5+r.permutation(5)]) for _ in range(5000)]; p = [(1+sum(sim(x, dt[k]) >= y for k in perm))/5001 for x, y in ((fo, ob), (T[:, 0], ob0))]
    print(f"h={h} cm | min n {min(n)} demos min n {min(len(DE[o, h]) for o in objs)} | giro {giro(T, ANG):.2f} {q(b)} | fixa |f| {abs(f):.2f} {q(abs(B[:, 0]))} eixo {eixo(f)} | camera {g.real:.2f} {q(B[:, 1].real)} imag {g.imag:.2f} {q(B[:, 1].imag)} | demos eixo {eixo(dt.mean())} forca {abs(dt.mean()):.2f} | sim demos x fixa {ob:.2f} p_dentro_do_lugar {p[0]:.3f}, x mancha0 {ob0:.2f} p {p[1]:.3f}")
