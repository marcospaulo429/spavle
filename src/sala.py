"""Experimento 6: troca a cena do LIBERO-Object pela sala de estar do LIBERO-90 (LIVING_ROOM_SCENE2), sem mexer em cena.py. Importar antes de usar Cena ou pose_camera."""
import os, numpy as np, cena
from libero.libero import benchmark, get_libero_path
OBJ = ["alphabet_soup", "butter", "milk", "orange_juice", "tomato_sauce"]
ALVOS_SALA = dict(alphabet_soup=np.array([-.10, -.15]), butter=np.array([.05, .05]), milk=np.array([.05, -.10]), orange_juice=np.array([0., -.25]), tomato_sauce=np.array([-.10, .05]))      # centro da regiao de cada alvo nas demos
CAM_SALA = np.array([0.6065773716836134, 0.0, 0.96]); MAO_SALA = np.array([-.060, 0.]); MAO_Z = .68      # QUAT0 e o mesmo da cena original
ESTADO = dict(tomato_sauce=1)      # no estado 0 o suco nasce tombado; nos outros alvos o 0 fica de pe
NOME = "LIVING_ROOM_SCENE2_pick_up_the_{}_and_put_it_in_the_basket"
def task(o):
    s = benchmark.get_benchmark_dict()["libero_90"](); i = [t.name for t in s.tasks].index(NOME.format(o)); t = s.get_task(i)
    return s, i, t, os.path.join(get_libero_path("bddl_files"), t.problem_folder, t.bddl_file)
def aplicar():
    cena.CAM0, cena.MAO0, cena.ALVOS = CAM_SALA, MAO_SALA, ALVOS_SALA
    def init(self, objeto, res=256, horizon=2000):
        self.objeto, self.centro = objeto, ALVOS_SALA[objeto]; s, i, t, b = task(objeto); self.instrucao = t.language; self.estado0 = s.get_task_init_states(i)[ESTADO.get(objeto, 0)]
        self.env = cena.OffScreenRenderEnv(bddl_file_name=b, camera_heights=res, camera_widths=res, horizon=horizon); self.env.seed(0)
    def preparar(self, desl_alvo=(0, 0), desl_mao=(0, 0), graus=None):      # igual a Cena.preparar, com a altura inicial da mao da sala
        self.env.reset(); self.env.set_init_state(self.estado0)
        if graus is not None: c = self.sim.model.camera_name2id("agentview"); self.sim.model.cam_pos[c], self.sim.model.cam_quat[c] = cena.pose_camera(self.centro, graus)
        j = f"{self.objeto}_1_joint0"; q = self.sim.data.get_joint_qpos(j).copy(); q[:2] = self.centro+np.asarray(desl_alvo); self.sim.data.set_joint_qpos(j, q); self.sim.forward()
        for _ in range(10): obs, *_ = self.env.step(cena.NADA)
        meta = np.array([*(MAO_SALA+np.asarray(desl_mao)), MAO_Z])
        for _ in range(60):
            d = meta-obs["robot0_eef_pos"]
            if np.linalg.norm(d) < .0015: break
            obs, *_ = self.env.step([*np.clip(d/.05*.8, -1, 1), 0, 0, 0, -1])
        for _ in range(3): obs, *_ = self.env.step(cena.NADA)
        self.mao_inicial = obs["robot0_eef_pos"].copy(); self.alvo_inicial = self.alvo(); return obs
    cena.Cena.__init__, cena.Cena.preparar = init, preparar
