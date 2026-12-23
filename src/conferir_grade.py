"""Confere, so na CPU, contatos e distancia ate o vizinho em cada posicao da grade. uso: python src/conferir_grade.py <passo>"""
import sys, os
from cena import *
from libero.libero.envs.env_wrapper import ControlEnv
passo = float(sys.argv[1]); s = benchmark.get_benchmark_dict()["libero_object"]()
for ob, c in ALVOS.items():
    i = [t.name for t in s.tasks].index(f"pick_up_the_{ob}_and_place_it_in_the_basket"); t = s.get_task(i); st = s.get_task_init_states(i)[0]
    env = ControlEnv(bddl_file_name=os.path.join(get_libero_path("bddl_files"), t.problem_folder, t.bddl_file), has_offscreen_renderer=False, use_camera_obs=False)
    env.seed(0); env.reset(); m, d = env.sim.model, env.sim.data; nomes = [n for n in m.body_names if n.endswith("_1_main")]; j = f"{ob}_1_joint0"
    def raiz(b):
        while m.body_parentid[b] and m.body_names[b] not in nomes: b = m.body_parentid[b]
        return m.body_names[b]
    r = []; toca = []
    for k, g in enumerate(grade(passo)):
        env.sim.set_state_from_flattened(st); q = d.get_joint_qpos(j).copy(); 
        if k == 0: q00 = q[:2].copy()
        q[:2] = c+g; d.set_joint_qpos(j, q); env.sim.forward()
        for x in range(d.ncon):
            p = {raiz(m.geom_bodyid[y]) for y in (d.contact[x].geom1, d.contact[x].geom2)}
            if f"{ob}_1_main" in p and len(p & set(nomes)) > 1: toca.append((k, *(p-{f"{ob}_1_main"})))
        r.append(min((round(float(np.linalg.norm(d.body_xpos[m.body_name2id(n)][:2]-(c+g))), 3), n[:-7]) for n in nomes if n != f"{ob}_1_main"))
    print(f"{ob:18s} centro-estado0 {np.round(q00-c, 3)} vizinho mais perto {min(r)} toca {sorted(set(toca))}", flush=True)
