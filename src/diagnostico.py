"""Qual intervencao derruba o OpenVLA? Uma mudanca por vez."""
import numpy as np, imageio, cena as C, politicas
from resumir import primeiro
c = C.Cena(); pol = politicas.OpenVLA()
def puro(k=0):
    c.env.reset(); c.env.set_init_state(ini[k])
    for _ in range(10): o, *_ = c.env.step(C.NADA)
    c.alvo_inicial = c.alvo(); return o
from libero.libero import benchmark
ini = benchmark.get_benchmark_dict()["libero_object"]().get_task_init_states(0)
import sys
V = {f"sem nada {k}": (lambda k=k: puro(k)) for k in range(1, 5)} if "estados" in sys.argv else {"sem nada": puro, "alvo no centro, mao 0": lambda: c.preparar(), "alvo no centro, mao +x2": lambda: c.preparar((0, 0), (.02, 0)), "mao -x2": lambda: c.preparar((0, 0), (-.02, 0)), "mao +y2": lambda: c.preparar((0, 0), (0, .02)), "alvo +5,0": lambda: c.preparar((.05, 0))}
for n, f in V.items():
    o = f(); print(n, "| mao", o["robot0_eef_pos"].round(4), "quat", o["robot0_eef_quat"].round(3), "garra", o["robot0_gripper_qpos"].round(3), "alvo", c.alvo_inicial.round(3), flush=True)
    G = []; M = []; s = False
    for t in range(280):
        a = np.asarray(pol.agir(o, c.instrucao), float); G.append(a[6]); M.append(o["robot0_eef_pos"].copy()); o, _, s, _ = c.env.step(a.tolist())
        if s: break
        if primeiro(np.array(G), 5) is not None and t > primeiro(np.array(G), 5)+12 and "sem nada" not in n: break
    k = primeiro(np.array(G), 5); print("   sucesso", s, "fecha t", k, "erro cm", None if k is None else ((M[k]-c.alvo_inicial)*100).round(1), "alvo subiu", round((c.alvo()[2]-c.alvo_inicial[2])*100, 1), flush=True)
print("FIM")
