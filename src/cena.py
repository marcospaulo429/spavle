"""Intervencoes na cena do LIBERO-Object: alvo, mao inicial e camera."""
import os, math
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[1]
os.environ.setdefault("MUJOCO_GL", "egl"); os.environ.setdefault("PYOPENGL_PLATFORM", "egl")
os.environ["HF_HOME"] = str(RAIZ / "envs/hf_cache")   # o cache da home nao tem permissao de escrita
_cfg = RAIZ / "envs" / "libero_config"; os.environ["LIBERO_CONFIG_PATH"] = str(_cfg)
_b = RAIZ / "third_party/LIBERO/libero/libero"
if not (_cfg / "config.yaml").exists():
    _cfg.mkdir(parents=True, exist_ok=True)
    (_cfg / "config.yaml").write_text("".join(f"{k}: {v}\n" for k, v in dict(
        benchmark_root=_b, bddl_files=_b/"bddl_files", init_states=_b/"init_files",
        datasets=RAIZ/"dados/libero", assets=_b/"assets").items()))
import numpy as np
from scipy.spatial.transform import Rotation as R
from libero.libero import benchmark, get_libero_path
from libero.libero.envs import OffScreenRenderEnv

_A, _B = np.array([-0.12, -0.24]), np.array([0.05, -0.10])      # os dois lugares do alvo no treino
ALVOS = {**{o: _A for o in ("alphabet_soup", "butter", "ketchup", "milk", "chocolate_pudding")},
         **{o: _B for o in ("tomato_sauce", "cream_cheese", "salad_dressing", "bbq_sauce", "orange_juice")}}
MAO0 = np.array([-0.148, 0.0])
CAM0 = np.array([0.8965773716836134, 0.0, 0.65])
NADA = [0, 0, 0, 0, 0, 0, -1]

def grade(passo=0.05):
    return [np.array([i, j]) * passo for i in (-1, 0, 1) for j in (-1, 0, 1)]

def poses(raios=(0.008, 0.016), n=8):
    return [r * np.array([math.cos(2*math.pi*(k + 0.5*q)/n), math.sin(2*math.pi*(k + 0.5*q)/n)])
            for q, r in enumerate(raios) for k in range(n)]

QUAT0 = np.array([0.6182166934013367, 0.3432307541370392, 0.3432314395904541, 0.6182177066802979])

def pose_camera(eixo_xy, graus, dist=1.0, altura=0.0):
    """Orbita rigida da camera original em torno da vertical que passa por eixo_xy (anti-horario visto de cima).
    0 grau = camera original; o ponto do eixo fica no mesmo pixel em qualquer angulo."""
    g = R.from_euler("z", graus, degrees=True); c = np.array([*eixo_xy, 0.0])
    pos = c + g.apply(CAM0 * [1, 1, 1] - c); pos[:2] = c[:2] + (pos[:2] - c[:2]) * dist; pos[2] += altura
    q = (g * R.from_quat(QUAT0[[1, 2, 3, 0]])).as_quat()
    return pos, q[[3, 0, 1, 2]]

class Cena:
    def __init__(self, objeto="alphabet_soup", res=256, horizon=2000):
        self.objeto, self.centro = objeto, ALVOS[objeto]
        suite = benchmark.get_benchmark_dict()["libero_object"]()
        nome = f"pick_up_the_{objeto}_and_place_it_in_the_basket"
        i = [suite.get_task(k).name for k in range(suite.n_tasks)].index(nome)
        t = suite.get_task(i); self.instrucao = t.language
        self.estado0 = suite.get_task_init_states(i)[0]
        self.env = OffScreenRenderEnv(bddl_file_name=os.path.join(get_libero_path("bddl_files"), t.problem_folder, t.bddl_file),
                                      camera_heights=res, camera_widths=res, horizon=horizon)
        self.env.seed(0)

    @property
    def sim(self): return self.env.sim
    def alvo(self): return self.sim.data.body_xpos[self.sim.model.body_name2id(f"{self.objeto}_1_main")].copy()

    def preparar(self, desl_alvo=(0, 0), desl_mao=(0, 0), graus=None):
        """graus=None mantem a camera original; numero = camera orbitada em torno do centro do treino (0 = original)."""
        self.env.reset(); self.env.set_init_state(self.estado0)
        if graus is not None:
            c = self.sim.model.camera_name2id("agentview")
            self.sim.model.cam_pos[c], self.sim.model.cam_quat[c] = pose_camera(self.centro, graus)
        junta = f"{self.objeto}_1_joint0"
        q = self.sim.data.get_joint_qpos(junta).copy(); q[:2] = self.centro + np.asarray(desl_alvo)
        self.sim.data.set_joint_qpos(junta, q); self.sim.forward()
        for _ in range(10): obs, *_ = self.env.step(NADA)
        meta = np.array([*(MAO0 + np.asarray(desl_mao)), 0.261])
        for _ in range(60):
            d = meta - obs["robot0_eef_pos"]
            if np.linalg.norm(d) < 0.0015: break
            obs, *_ = self.env.step([*np.clip(d/0.05*0.8, -1, 1), 0, 0, 0, -1])
        for _ in range(3): obs, *_ = self.env.step(NADA)
        self.mao_inicial = obs["robot0_eef_pos"].copy(); self.alvo_inicial = self.alvo()
        return obs
