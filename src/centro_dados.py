"""Experimento 7: fase2_dados.py com o centro das vistas de treino em +30 graus. Mesmos sorteios; todas as vistas giram 30.
uso: python src/centro_dados.py <indice da task 0-9> [quantos quadros, para teste]"""
import sys, json
import h5py, numpy as np
from cena import RAIZ, R, pose_camera
from libero.libero import benchmark, get_libero_path
from libero.libero.envs import OffScreenRenderEnv
import cv2, os
K, RES, CENTRO = 4, 224, 30
i = int(sys.argv[1]); lim = int(sys.argv[2]) if len(sys.argv) > 2 else 0; s = benchmark.get_benchmark_dict()["libero_object"](); t = s.get_task(i); rng = np.random.default_rng(100+i)
sai = RAIZ/("runs/exp7_centro30/teste_dados" if lim else "dados/centro30"); sai.mkdir(parents=True, exist_ok=True)
env = OffScreenRenderEnv(bddl_file_name=os.path.join(get_libero_path("bddl_files"), t.problem_folder, t.bddl_file), camera_heights=256, camera_widths=256)
env.seed(0); env.reset(); sim = env.sim; cam = sim.model.camera_name2id("agentview")
obj = t.name.replace("pick_up_the_", "").replace("_and_place_it_in_the_basket", "")
def foto(pos, quat):
    sim.model.cam_pos[cam], sim.model.cam_quat[cam] = pos, quat; sim.forward()
    im = sim.render(camera_name="agentview", height=256, width=256)[::-1, ::-1]
    return cv2.resize(im, (RES, RES), interpolation=cv2.INTER_AREA)
def vazio(a, ant): return np.linalg.norm(a[:6]) < 1e-4 and (ant is None or a[6] == ant[6])
f = h5py.File(RAIZ/f"dados/libero/libero_object/{t.name}_demo.hdf5", "r")["data"]
A, S, D, V, C = [], [], [], [], []; fechos = []
for d in sorted(f, key=lambda x: int(x[5:])):
    g = f[d]; a = g["actions"][()]; st = g["states"][()]; o = g["obs"]; ant = None; n0 = len(A)
    est = np.concatenate([o["ee_pos"][()], o["ee_ori"][()], o["gripper_states"][()]], 1)
    sim.set_state_from_flattened(st[0]); sim.forward(); b = sim.model.body_name2id(f"{obj}_1_main"); alvo = sim.data.body_xpos[b].copy()
    j = np.flatnonzero((a[1:, 6] > 0) & (a[:-1, 6] <= 0))
    if len(j): fechos.append([*est[j[0]+1, :3], *alvo])
    for k in range(len(a)):
        if lim and len(A) >= lim: break
        if vazio(a[k], ant): continue
        ant = a[k]; sim.set_state_from_flattened(st[k]); v = [foto(*pose_camera(alvo[:2], CENTRO))]; ang = [float(CENTRO)]
        for _ in range(K):
            th = CENTRO+rng.uniform(-45, 45); eixo = alvo[:2] + rng.uniform(-.05, .05, 2)
            v.append(foto(*pose_camera(eixo, th, rng.uniform(.92, 1.1), rng.uniform(-.05, .05)))); ang.append(th)
        A.append(a[k]); S.append(est[k]); D.append(int(d[5:])); V.append(np.stack(v)); C.append(ang)
np.save(sai/f"{i}_img.npy", np.stack(V)); np.savez(sai/f"{i}.npz", acao=np.array(A, np.float32), estado=np.array(S, np.float32), demo=np.array(D), ang=np.array(C), fechos=np.array(fechos))
(sai/f"{i}.json").write_text(json.dumps(dict(instrucao=t.language, objeto=obj, quadros=len(A)))); print("OK", t.name, len(A))
