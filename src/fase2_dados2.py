"""Experimento 4: a mesma cena de fase2_dados.py vista por uma segunda camera, 90 graus ao lado de cada vista.
uso: python src/fase2_dados2.py <indice da task 0-9> [quantos quadros, para teste]"""
import sys, json
import h5py, numpy as np
from cena import RAIZ, R, pose_camera
from libero.libero import benchmark, get_libero_path
from libero.libero.envs import OffScreenRenderEnv
import cv2, os
K, RES = 4, 224
i = int(sys.argv[1]); lim = int(sys.argv[2]) if len(sys.argv) > 2 else 0; C = []; s = benchmark.get_benchmark_dict()["libero_object"](); t = s.get_task(i); rng = np.random.default_rng(100+i)
sai = RAIZ/"dados/fase2"; sai.mkdir(parents=True, exist_ok=True)
env = OffScreenRenderEnv(bddl_file_name=os.path.join(get_libero_path("bddl_files"), t.problem_folder, t.bddl_file), camera_heights=256, camera_widths=256)
env.seed(0); env.reset(); sim = env.sim; cam = sim.model.camera_name2id("agentview")
obj = t.name.replace("pick_up_the_", "").replace("_and_place_it_in_the_basket", "")
def foto(pos, quat):
    sim.model.cam_pos[cam], sim.model.cam_quat[cam] = pos, quat; sim.forward()
    im = sim.render(camera_name="agentview", height=256, width=256)[::-1, ::-1]
    return cv2.resize(im, (RES, RES), interpolation=cv2.INTER_AREA)
def vazio(a, ant): return np.linalg.norm(a[:6]) < 1e-4 and (ant is None or a[6] == ant[6])
f = h5py.File(RAIZ/f"dados/libero/libero_object/{t.name}_demo.hdf5", "r")["data"]
V = []
for d in sorted(f, key=lambda x: int(x[5:])):
    g = f[d]; a = g["actions"][()]; st = g["states"][()]; ant = None
    sim.set_state_from_flattened(st[0]); sim.forward(); b = sim.model.body_name2id(f"{obj}_1_main"); alvo = sim.data.body_xpos[b].copy()
    for k in range(len(a)):
        if vazio(a[k], ant): continue
        ant = a[k]; sim.set_state_from_flattened(st[k]); v = [foto(*pose_camera(alvo[:2], 90))]
        for _ in range(K):      # mesmos sorteios de fase2_dados.py, na mesma ordem
            th = rng.uniform(-45, 45); eixo = alvo[:2] + rng.uniform(-.05, .05, 2); v.append(foto(*pose_camera(eixo, th+90, rng.uniform(.92, 1.1), rng.uniform(-.05, .05)))); C.append(th)
        V.append(np.stack(v))
        if lim and len(V) >= lim: break
    if lim and len(V) >= lim: break
z = np.load(sai/f"{i}.npz")["ang"][:len(V), 1:].ravel(); assert np.allclose(z, C), "sorteios diferentes"
if lim: import imageio; imageio.imwrite(RAIZ/f"runs/exp4_duas/amostra_{i}.png", np.concatenate([np.concatenate(list(np.load(sai/f"{i}_img.npy", mmap_mode="r")[j]), 1) for j in (0, lim-1)]+[np.concatenate(list(V[j]), 1) for j in (0, lim-1)]))
else: assert len(V) == len(np.load(sai/f"{i}.npz")["acao"]); np.save(sai/f"{i}_img2.npy", np.stack(V))
print("OK2", t.name, len(V))
