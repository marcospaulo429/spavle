"""Confere a cena: geometria, orbita da camera, poses da mao e imagens."""
import numpy as np, imageio, cena as C
c = C.Cena(); o = c.preparar(); s = c.sim; k = s.model.camera_name2id("agentview")
print("base", s.data.body_xpos[s.model.body_name2id("robot0_base")], "mao", o["robot0_eef_pos"], "alvo", c.alvo())
print("camera0", s.model.cam_pos[k], s.model.cam_quat[k], "orbita0", *C.pose_camera(c.centro, 0))
ims = [o["agentview_image"][::-1, ::-1]]
for g in (0, 15, 30, -30): 
    o = c.preparar(graus=g); ims.append(o["agentview_image"][::-1, ::-1]); print(g, s is c.sim, c.sim.model.cam_pos[k].round(3))
print("orbita 0 igual a original:", int(np.abs(ims[0].astype(int)-ims[1]).max()))
raw = c.sim.render(camera_name="agentview", height=256, width=256)[::-1, ::-1]; print("render direto == obs:", int(np.abs(raw.astype(int)-ims[-1]).max()))
for d in ((-.05, -.05), (.05, .05)): ims.append(c.preparar(d)["agentview_image"][::-1, ::-1])
e = [np.linalg.norm(c.preparar((0, 0), q) ["robot0_eef_pos"][:2] - C.MAO0 - q) for q in C.poses()[::5]]; print("erro ao posicionar a mao (mm)", np.round(np.array(e)*1000, 1))
imageio.imwrite(C.RAIZ/"runs/fase1/1_preparar/conferencia.png", np.concatenate(ims, 1))
