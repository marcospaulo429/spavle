"""Roda uma condicao e grava dados brutos. Retoma de onde parou.
uso: python src/rodar.py configs/x.json [--limite N]"""
import json, subprocess, sys, time
from pathlib import Path
import numpy as np
from cena import Cena, grade, poses, RAIZ
import politicas
from scipy.spatial.transform import Rotation as R

cfg = json.loads(Path(sys.argv[1]).read_text()); lim = int(sys.argv[3]) if "--limite" in sys.argv else None; sys.argv = sys.argv[:1]
sai = RAIZ/"runs"/cfg["saida"]; (sai/"passos").mkdir(parents=True, exist_ok=True); arq = sai/"episodios.jsonl"
feitos = {json.loads(l)["id"] for l in arq.open()} if arq.exists() else set()
git = subprocess.run(["git", "rev-parse", "HEAD"], cwd=RAIZ, capture_output=True, text=True).stdout.strip()
G = grade(cfg.get("passo_grade", .05)); Q = [np.add(q, cfg.get("desl_mao", [0, 0])) for q in poses()]
plano = [(a, p, q) for a in cfg["angulos"] for q in cfg.get("poses", range(16)) for p in cfg.get("posicoes", range(9))]
plano = [x for x in plano if f"{x[0]}_{x[1]}_{x[2]}" not in feitos][:lim]
print("faltam", len(plano), flush=True)
cena = Cena(cfg["objeto"]); pol = politicas.POLITICAS[cfg["modelo"]](); pol.cena = cena
for n, (ang, p, q) in enumerate(plano):
    t0 = time.time(); obs = cena.preparar(G[p], Q[q], ang); pol.semente = p*16+q; pol.reset(); L = []; quadros = []; fecho = None; suc = False; ant = -1; seg = 0; fim = None
    c = cena.sim.model.camera_name2id("agentview")
    for t in range(cfg.get("max_passos", 280)):
        if t % 4 == 0: quadros.append(obs["agentview_image"][::-1, ::-1].copy())
        a = np.asarray(pol.agir(obs, cena.instrucao), float); m, o = obs["robot0_eef_pos"].copy(), cena.alvo()
        L.append(np.concatenate([m, obs["robot0_eef_quat"], o, a, obs["robot0_gripper_qpos"]]))
        if fecho is None and a[6] > 0 and ant <= 0: fecho = dict(t=t, mao=m.tolist(), alvo=o.tolist())
        ant = a[6]; obs, _, done, _ = cena.env.step(a.tolist())
        if done: suc = True; break
        seg = seg+1 if a[6] > 0 else 0                       # fechamento sustentado: 5 comandos seguidos
        if fim is None and seg == 5: fim = t + cfg.get("passos_apos_fechar", 40)
        if fim is not None and t >= fim: break
    ident = f"{ang}_{p}_{q}"; np.save(sai/"passos"/f"{ident}.npy", np.array(L, np.float32))
    if q % 8 == 0 or cfg.get("video_todos"):
        import imageio; imageio.mimsave(sai/"passos"/f"{ident}.mp4", quadros, fps=10)
    r = dict(id=ident, modelo=cfg["modelo"], ckpt=cfg.get("ckpt", pol.ckpt), commit=git, objeto=cfg["objeto"], angulo=ang, pos=p, pose=q, semente=7,
             desl=G[p].tolist(), desl_mao=Q[q].tolist(), mao_inicial=cena.mao_inicial.tolist(), alvo_inicial=cena.alvo_inicial.tolist(),
             cam_pos=cena.sim.model.cam_pos[c].tolist(), cam_quat=cena.sim.model.cam_quat[c].tolist(), base=[-.6, 0, 0],
             sucesso=suc, pegou=bool(max(x[9] for x in L)-L[0][9] > .03), fecho=fecho, dist_min=float(min(np.linalg.norm(x[:2]-x[7:9]) for x in L)), passos=len(L), seg=round(time.time()-t0, 1))
    with arq.open("a") as f: f.write(json.dumps(r)+"\n")
    e = None if not fecho else np.round((np.array(fecho["mao"])-cena.alvo_inicial)[:2]*100, 1).tolist()
    print(n+1, ident, "pegou" if r["pegou"] else "nao", "erro_cm", e, r["seg"], "s", flush=True)
