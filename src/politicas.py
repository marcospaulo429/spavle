"""Politicas com a mesma interface: agir(obs, instrucao) -> acao de 7 valores para o ambiente."""
import sys
from collections import deque
from types import SimpleNamespace
import numpy as np
from cena import RAIZ

class OpenVLA:
    ckpt = "checkpoints/openvla-object"
    def __init__(self):
        sys.path.insert(0, str(RAIZ/"third_party/openvla"))
        from experiments.robot.robot_utils import get_model, get_action, normalize_gripper_action, invert_gripper_action, set_seed_everywhere
        from experiments.robot.openvla_utils import get_processor
        from experiments.robot.libero.libero_utils import get_libero_image
        set_seed_everywhere(7)
        self.cfg = SimpleNamespace(model_family="openvla", pretrained_checkpoint=str(RAIZ/self.ckpt), load_in_8bit=False,
                                   load_in_4bit=False, center_crop=True, unnorm_key="libero_object")
        import experiments.robot.openvla_utils as U; orig = U.AutoModelForVision2Seq.from_pretrained   # flash-attn nao compila aqui
        U.AutoModelForVision2Seq.from_pretrained = lambda *a, **k: orig(*a, **{**k, "attn_implementation": "sdpa"})
        self.m = get_model(self.cfg); self.p = get_processor(self.cfg)
        if self.cfg.unnorm_key not in self.m.norm_stats: self.cfg.unnorm_key += "_no_noops"
        self.img, self.ga, self.ng, self.ig = get_libero_image, get_action, normalize_gripper_action, invert_gripper_action
    def reset(self): pass
    def agir(self, obs, instr):
        a = self.ga(self.cfg, self.m, {"full_image": self.img(obs, 224)}, instr, processor=self.p)
        return self.ig(self.ng(a, binarize=True))

class OFTPlus:
    ckpt = "checkpoints/oft-plus"
    def __init__(self):
        sys.path.insert(0, str(RAIZ/"third_party/openvla-oft")); sys.argv = sys.argv[:1] + ["libero"]
        from experiments.robot.libero import run_libero_eval as E
        self.E = E; E.set_seed_everywhere(7) if hasattr(E, "set_seed_everywhere") else None
        self.cfg = E.GenerateConfig(pretrained_checkpoint=str(RAIZ/self.ckpt), task_suite_name="libero_object")
        self.m, self.h, self.pp, self.n, self.p = E.initialize_model(self.cfg); self.q = deque()
    def reset(self): self.q.clear()
    def agir(self, obs, instr):
        if not self.q:
            o, _ = self.E.prepare_observation(obs, 224)
            self.q.extend(self.E.get_action(self.cfg, self.m, o, instr, processor=self.p, action_head=self.h, proprio_projector=self.pp,
                                            noisy_action_projector=self.n, use_film=False))
        return self.E.process_action(self.q.popleft(), "openvla")

class Roteiro:
    """Controlador roteirizado: vai acima do centro do alvo, desce, fecha e levanta."""
    ckpt = "roteiro"
    def __init__(self): self.cena = None
    def reset(self): self.fase = 0; self.t = 0; self.soma = np.zeros(3)
    def agir(self, obs, instr):
        m, alvo = obs["robot0_eef_pos"], self.cena.alvo(); g = -1
        z = {0: 0.20, 1: self.z_pega, 2: self.z_pega, 3: 0.25}[self.fase]
        if self.fase < 2: self.xy = alvo[:2]
        d = np.array([*self.xy, z]) - m; self.t += 1
        self.soma = np.clip(self.soma + d*0.15, -.02, .02) if np.linalg.norm(d) < .02 else np.zeros(3)   # tira o erro estatico do controle
        if self.fase == 0 and np.linalg.norm(d) < .004: self.fase = 1
        elif self.fase == 1 and np.linalg.norm(d) < .0015: self.fase, self.t = 2, 0
        elif self.fase == 2 and self.t > 15: self.fase = 3
        return np.array([*np.clip((d+self.soma)/0.05*0.7, -1, 1), 0, 0, 0, 1 if self.fase >= 2 else -1])
    z_pega = 0.05

POLITICAS = {"openvla": OpenVLA, "oft-plus": OFTPlus, "roteiro": Roteiro}

class Pi05:
    """Cliente do fase2_servidor.py. So a camera de cena; executa 5 de 10 acoes por consulta."""
    porta = 6011; ckpt = "servidor"
    def __init__(self):
        from multiprocessing.connection import Client
        import cv2; self.cv2 = cv2; self.con = Client(("127.0.0.1", self.porta), authkey=b"spavle"); self.q = deque(); self.n = 0
    def reset(self): self.q.clear(); self.n = 1000*getattr(self, "semente", 0)     # semente por posicao e pose, igual em todos os angulos: ruido pareado
    def agir(self, obs, instr):
        if not self.q:
            im = self.cv2.resize(obs["agentview_image"][::-1, ::-1], (224, 224), interpolation=self.cv2.INTER_AREA)
            self.con.send((im, instr, self.n)); self.n += 1; self.q.extend(self.con.recv()[:5])
        a = np.array(self.q.popleft(), float); a[6] = 1. if a[6] > 0 else -1.
        return np.clip(a, -1, 1)
POLITICAS["pi05"] = Pi05

class Pi05Duas(Pi05):
    """Experimento 4: segunda camera de cena, a principal girada 90 graus em torno do centro do treino. Precisa do servidor com DUAS_CAMERAS=1."""
    def agir(self, obs, instr):
        if not self.q:
            from scipy.spatial.transform import Rotation as R
            s = self.cena.sim; c = s.model.camera_name2id("agentview"); p0, q0 = s.model.cam_pos[c].copy(), s.model.cam_quat[c].copy(); g = R.from_euler("z", 90, degrees=True); e = np.array([*self.cena.centro, 0.])
            s.model.cam_pos[c] = e+g.apply(p0-e); s.model.cam_quat[c] = (g*R.from_quat(q0[[1, 2, 3, 0]])).as_quat()[[3, 0, 1, 2]]; s.forward()
            i2 = s.render(camera_name="agentview", height=256, width=256)[::-1, ::-1]; s.model.cam_pos[c], s.model.cam_quat[c] = p0, q0; s.forward()
            red = lambda x: self.cv2.resize(x, (224, 224), interpolation=self.cv2.INTER_AREA)
            self.con.send((np.stack([red(obs["agentview_image"][::-1, ::-1]), red(i2)]), instr, self.n)); self.n += 1; self.q.extend(self.con.recv()[:5])
        a = np.array(self.q.popleft(), float); a[6] = 1. if a[6] > 0 else -1.
        return np.clip(a, -1, 1)
POLITICAS["pi05-duas"] = Pi05Duas

class Smol(Pi05): """Experimento 5: mesmo cliente, servido por smol_servidor.py."""
POLITICAS["smolvla"] = Smol
