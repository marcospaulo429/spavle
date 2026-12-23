# Trabalhos relacionados: direção do erro em VLAs

SpaVLE @ ICLR 2027. Prazo: 25/01/2027. Versão de 22/12/2026.

**Como foi feito:** 30 papers relidos no texto completo do arXiv e 5 trabalhos de neurociência lidos pela página, pelo PDF ou pelo resumo. "Não informado" quer dizer que o paper não diz. O que é proposta nossa está marcado como proposta.

A tese e os próximos passos estão em `01_tese_e_proximos_passos.md`.

---

## 1. Trabalhos relacionados (rascunho em inglês, para o paper)

> Rascunho de apoio. O SpaVLE exige declarar o uso de IA e não aceita texto puramente gerado, então reescreva com a sua voz.

**Reference frames in human reaching.** Pointing errors have long been used to infer how the brain represents target location. McIntyre et al. (1997) found that variable errors are anisotropic and that the major axes of their ellipsoids point toward the eyes, regardless of workspace region, effector hand, starting position, or head rotation. McIntyre et al. (1998) refined this account with constant error, variable error, and local distortion, and reported that the pattern depends on lighting and memory delay. Other work supports shoulder-centered origins (Soechting and Flanders, 1989). Admiraal et al. (2003) caution that part of the eye-directed orientation follows from gaze drift, which is why orientation alone is weak evidence and an intervention on the viewpoint is needed. More recently, Wang et al. (2024) attribute motor biases mainly to a misalignment between eye-centric and body-centric representations. We bring this error-based methodology to vision-language-action (VLA) policies, where the viewpoint can be manipulated exactly.

**Position memorization in VLAs.** Policies that nearly saturate LIBERO (Liu et al., 2023) often fail when objects move. LIBERO-PRO (Zhou et al., 2025) and LIBERO-Plus (Fei et al., 2025) document this collapse. Grant et al. (2026) show that injected motor programs return to recorded workspace coordinates, but note that they did not apply a rigid transform to the world, so absolute and scene-relative binding remain confounded. Shen et al. (2026a) decompose predicted motion into components toward the target and back toward its training position, and Zhang et al. (2026b) score where the gripper first closes. Elseiagy and Li (2026) report that, after a late object displacement, π0.5 first closes nearer the old location in 113 of 127 runs. These studies classify where a policy goes. They do not characterize the distribution of the residual error around the target.

**Viewpoint robustness and action frames.** Camera shifts are among the most damaging perturbations for VLAs (Fei et al., 2025; Cui et al., 2026). Remedies include predicting actions in the camera frame (Zhang et al., 2025; Li et al., 2026a), robot-centric pointmaps (Lee et al., 2026), cross-view consistency (Huang et al., 2026), and restoring the training view (Lyu et al., 2026) or the camera-to-base transform (Li et al., 2026b). These methods choose a frame by design and report success rates. Closest to our question, Lyu et al. (2026) observe that under a shifted camera the first planned motion keeps roughly the right direction (1–4° error) but misjudges its magnitude by 17–28%. Shen et al. (2026b) find that 259 of 269 residual reach failures of one policy involve four targets displaced straight toward the scene camera. In the standard LIBERO layout, however, the scene camera faces the robot from the opposite side of the workspace, so for objects near the midline a displacement toward the camera is also a displacement away from the base. Without moving the camera, these observations cannot fully separate a camera-centered from a body-centered account. Wang et al. (2026a) redirect the camera of policies that choose their own view and shift the grasp plan by a median of 3.6 cm; we study fixed-camera VLAs and ask whether the error distribution itself rotates.

**Depth cues.** Vision-language models rely on image-plane cues for depth. Min et al. (2026) show that they entangle vertical position with distance, and Zou and Marttinen (2026) show that apparent size and vertical position override depth information that remains decodable. Neither work involves actions. In manipulation, LIBERO-PRO (Zhou et al., 2025) varies object scale together with color and texture but reports only success rates, Xue et al. (2026) rescale wrist images and describe, without measuring it, shallower or deeper grasps, while Yang et al. (2026) find that depth is poorly retained by a VLA encoder. Humans combine familiar size with binocular disparity when reaching, with individually different weights (Schubert et al., 2019). We test the same cue in a VLA by changing the physical size of the object while keeping its location fixed, and by measuring the displacement of the grasp in centimeters.

**Our contribution.** To our knowledge, no prior work measures the shape of a VLA's reaching-error distribution and tests, by rotating only the camera, whether that shape follows the camera, the robot base, the training location, or the hand-to-target path.

### Diferença em uma linha por paper

| Paper | O mais perto que chegou | O que falta |
|---|---|---|
| [Lyu et al., 2026](https://arxiv.org/abs/2611.24455) Homeward | Ângulo e tamanho do primeiro movimento com câmera deslocada | Não mede onde a mão termina nem se o erro gira |
| [Shen et al., 2026b](https://arxiv.org/abs/2612.23524) | 259 de 269 falhas para o lado da câmera | Conta falhas; não gira a câmera |
| [Shen et al., 2026a](https://arxiv.org/abs/2612.21161) | Movimento para o alvo contra movimento para o treino | Não mede a forma do erro; sem giro de câmera |
| [Zhang et al., 2026b](https://arxiv.org/abs/2611.32206) | Primeiro fechamento da garra, por categoria | Sem vetor nem ângulo |
| [Elseiagy e Li, 2026](https://arxiv.org/abs/2612.32277) | Primeiro fechamento perto do lugar antigo | Gira a câmera só 5° e mede sucesso |
| [Grant et al., 2026](https://arxiv.org/abs/2603.19233) | Movimento preso a coordenadas absolutas | Declara que não separou absoluto de relativo à cena |
| [Wang et al., 2026a](https://arxiv.org/abs/2612.35085) | Redirecionar a câmera desloca a pega em 3,6 cm | Modelos que escolhem a própria vista |
| [Wang et al., 2026b](https://arxiv.org/abs/2605.28736) | Conta erro de profundidade e lateral, a olho | Só remove câmeras |
| [Zou e Marttinen, 2026](https://arxiv.org/abs/2610.17976) | Tamanho aparente engana VLMs | Sem robô |

---

## 2. O que cada paper usou

### Posição e memorização

| Paper | Simulador e benchmark | Tasks | Modelos | Perturbação | Protocolo | Métrica |
|---|---|---|---|---|---|---|
| [2612.21161](https://arxiv.org/abs/2612.21161) | LIBERO-Object, LIBERO-PRO | 10 do Object; real: pegar esponja (Franka) | π0.5, π0.5 LoRA, OpenVLA-OFT, SimVLA, VLA-Adapter, X-VLA, UniVLA, probe DINOv2, GraspGen | Alvo movido 16 a 26 cm | 100 a 500 episódios por política; real: 20 por condição | Sucesso, pega (5 cm de elevação), *net motion* |
| [2612.23524](https://arxiv.org/abs/2612.23524) | LIBERO-Object, RoboTwin 2.0 | 10 do Object; 8 bimanuais; real: esponja amarela | SimVLA, VLA-Adapter-Pro, π0.5 | Alvo a pelo menos 15 cm do treino | 400 episódios por checkpoint, 280 passos, 3 a 5 sementes | Sucesso na troca, *route replay*, estágio da falha |
| [2612.32277](https://arxiv.org/abs/2612.32277) | LIBERO (4 suítes), LIBERO-90 | 40 de treino + 59 do LangGap + 27 do LIBERO-90 | π0.5 (`pi05_libero`) | Objeto 5 a 20 cm em 24 direções; câmera 5 cm ou 5°; cena 10 cm | 10.059 episódios | Sucesso, primeira pega, alcance a 5 cm |
| [2611.32206](https://arxiv.org/abs/2611.32206) | LIBERO, PRO, Plus, CF | 10 por suíte + variantes | OpenVLA-OFT, SmolVLA, TurboVLA, π0-FAST, π0, π0.5 | Troca de 17,9 a 38,2 cm; grade de 6 lugares por objeto | 500 episódios por célula | *Reach* pelo primeiro fechamento, sucesso |
| [2603.19233](https://arxiv.org/abs/2603.19233) | LIBERO, MetaWorld, SimplerEnv, ALOHA | 40 + 50 + 10 + 2; real: 7 no UR10e | 5 VLAs, entre eles π0.5, OFT, SmolVLA e GR00T N1.5, mais ACT | Injeção de ativações; objeto 10 a 15 cm no real | Mais de 420.000 episódios | Cosseno de ação, DTW, sucesso |
| [2510.03827](https://arxiv.org/abs/2510.03827) | LIBERO-PRO | 40 do LIBERO, modificadas | OpenVLA, π0, π0.5 | Objeto (cor, textura e **escala**), posição, instrução, task, ambiente | 50 episódios por task | Sucesso |
| [2612.32225](https://arxiv.org/abs/2612.32225) | LIBERO-PRO, LIBERO-Plus | 40 do PRO; real: "put the tape on the plate" | π0.5, π0, OpenVLA-OFT, Diffusion Policy, ACT | 7 a 35 cm em profundidade, 7 a 28 cm lateral | 500 episódios por suíte | Sucesso pareado |
| [2612.35085](https://arxiv.org/abs/2612.35085) | RLBench, Ravens | light bulb, push buttons, groceries, shape sorter, square peg; place-red-in-green | RVT-2, SAM2Act, See2Act | Troca de objetos após a escolha da vista; câmera redirecionada | 120 a 160 layouts por teste | Escolha do alvo, deslocamento em cm |
| [2610.06235](https://arxiv.org/abs/2610.06235) | LIBERO, RoboTwin 2.0 | 40 + 50 | π0.5, GR00T N1.7, FastWAM, LingBot-VA | Só a instrução | 60 instâncias (Object); 100 por task (RoboTwin) | Tendência ao alvo, sucesso, sonda linear |

### Câmera e referencial

| Paper | Simulador e benchmark | Tasks | Modelos | Câmera | Protocolo | Métrica |
|---|---|---|---|---|---|---|
| [2510.13626](https://arxiv.org/abs/2510.13626) | LIBERO-Plus | 40 do LIBERO, 10.030 variantes | OpenVLA, OFT, OFT_w, OFT_m, NORA, WorldVLA, UniVLA, π0, π0-FAST, RIPT-VLA | Distância 1,01 a 2,00×; cones de 15° a 75°; giro de 2° a 10° | Episódios por condição não informados | Sucesso |
| [2608.06965](https://arxiv.org/abs/2608.06965) | LIBERO, LIBERO-Plus | 40; real: bateria na caixa, fechar notebook, tirar fone do suporte | π0.5 **sem punho** | Trilha de câmera do Plus | 1.599 variantes × 3; 3 sementes | Sucesso |
| [2611.24360](https://arxiv.org/abs/2611.24360) | LIBERO-PoseShift, LIBERO-Plus | 10 do Spatial + 10 do LIBERO-10; 4 reais (UR5e) | π0.5 | Câmera até 10 cm e 10°; base até 10 cm e 15° | 2.000 episódios por modelo | Sucesso, erro da pose estimada |
| [2611.24455](https://arxiv.org/abs/2611.24455) | LIBERO-Plus | 4 suítes, 1.599 variantes | OpenVLA-OFT, π0.5, π0, OpenVLA | Órbitas até 60°; deriva; lente 35° e 55° | Cerca de 300.000 rollouts | Sucesso, **ângulo e tamanho do primeiro movimento** |
| [2607.05396](https://arxiv.org/abs/2607.05396) | RLBench | slide block to target, push buttons, take umbrella out of umbrella stand, close laptop lid, lamp off, put knife on chopping board | π0, GR00T N1.7 (sem punho) | **−90° a 90° em torno da base**, de 5 em 5 | 50 episódios por task e vista | Sucesso, erro mão-olho |
| [2508.13103](https://arxiv.org/abs/2508.13103) | ManiSkill2 | PickCube, StackCube, PickSingleYCB, PickClutterYCB, PickSingleEGAD; 15 reais | OC-VLA, base do robô, OpenVLA-OFT, π0 | Vistas aleatórias | 100 por família; real: 10 por task | Sucesso |
| [2607.11498](https://arxiv.org/abs/2607.11498) | RoboCasa | 24; 4 reais | π0.5 e variantes | Ruído de 5 cm/3° e 10 cm/6° no treino | 150 episódios por task | Sucesso |
| [2607.02322](https://arxiv.org/abs/2607.02322) | Só real (SO-101) | Caneta no porta-canetas; 5 objetos | GR00T N1, ACT, Diffusion, π0 | Câmera em movimento | 400 + 100 episódios | Sucesso |
| [2612.05956](https://arxiv.org/abs/2612.05956) | RoboCasa, LIBERO-Plus | 24; 3 reais | GR00T N1.6, π0, Diffusion Policy | Deslocamentos de 0,28 a 0,44 m e 16° a 30° | 720 episódios por condição | Sucesso, distância de ação |
| [2609.36518](https://arxiv.org/abs/2609.36518) | LIBERO-MAX | 40 | 14 políticas | Câmera muda no meio da task | 16.000 rollouts por política | Diferença pareada de sucesso |
| [2610.18843](https://arxiv.org/abs/2610.18843) | LIBERO-RIG (robosuite/MuJoCo) | 4 suítes | OFT, OFT-Plus, π0, π0.5, X-VLA, NORA, MolmoAct, Cosmos Policy, LingBot-VA | Giro de 2° a 25°; órbita de 5° a 50° | 500 episódios por condição | Sucesso |

### Profundidade, tamanho e representação

| Paper | Dados | Tasks | Modelos | O que muda | Métrica |
|---|---|---|---|---|---|
| [2610.17976](https://arxiv.org/abs/2610.17976) | Cenas renderizadas, SUN RGB-D | "Which object is closer to the camera?" | Qwen3-VL, LLaVA-OV, InternVL3, Gemma-4, SpaceThinker | Tamanho aparente e altura na imagem | Acurácia com pistas de acordo e em conflito |
| [2605.30161](https://arxiv.org/abs/2605.30161) | SpatialTunnel (Blender), EmbSpatial, CV-Bench | Perto ou longe | Molmo, NVILA, Qwen, RoboRefer, GPT-5.2, Gemini 2.5 Pro | Altura e tamanho | Diferença entre casos consistentes e contrários |
| [2603.02139](https://arxiv.org/abs/2603.02139) | Robomimic, MimicGen (MuJoCo) | Square, Tool Hang, Coffee, Threading, Assembly, Mug Cleanup; reais: Pick Cup, Fold Towel, Hang Chinese Knot | Diffusion Policy, π0.5 | Lente e corte da imagem de 0,7 a 1,3 | Sucesso, pontuação normalizada |
| [2605.24642](https://arxiv.org/abs/2605.24642) | RoboCasa, LIBERO, Unitree G1 | 8 pick-and-place do RoboCasa | GR00T N1.5 + VGGT | Forma de injetar geometria | Erro de profundidade, sucesso |
| [2610.20840](https://arxiv.org/abs/2610.20840) | MolmoSpaces, DROID | "Pick up the X"; "…and place it in or on the Y" | MolmoBot, π0.5, MolmoAct2 | Teleporte de objeto e braço | Sonda linear, edição de ativações |
| [2509.25390](https://arxiv.org/abs/2509.25390) SpinBench | Infinigen, ABO, carros, rostos | 51 subtipos de rotação e perspectiva | Dezenas de VLMs | Ponto de vista | Acurácia, kappa, consistência |
| [2605.28736](https://arxiv.org/abs/2605.28736) | Real (SO-101) | Pegar e esticar fio de sutura | ACT, Diffusion Policy, π0, SmolVLA | Remove uma câmera | Sucesso; tipo de erro, a olho |

---

## 3. Tasks exatas

### LIBERO-Object, a suíte do nosso experimento

Todas no formato "pick up the X and place it in the basket":

1. alphabet soup
2. cream cheese
3. salad dressing
4. bbq sauce
5. ketchup
6. tomato sauce
7. butter
8. milk
9. chocolate pudding
10. orange juice

Ketchup, butter, milk e chocolate pudding são os quatro alvos que falharam para o lado da câmera em Shen et al. (2026b).

### LIBERO-Spatial

"pick up the black bowl … and place it on the plate", com: between the plate and the ramekin; next to the ramekin; from table center; on the cookie box; in the top drawer of the wooden cabinet; on the ramekin; next to the cookie box; on the stove; next to the plate; on the wooden cabinet.

Não serve para o experimento principal: a tigela é pega pela borda, o que já cria um desvio em relação ao centro.

### LIBERO-Goal

open the middle drawer of the cabinet; put the bowl on the stove; put the wine bottle on top of the cabinet; open the top drawer and put the bowl inside; put the bowl on top of the cabinet; push the plate to the front of the stove; put the cream cheese in the bowl; turn on the stove; put the bowl on the plate; put the wine bottle on the rack.

### LIBERO-10 (Long)

put both the alphabet soup and the tomato sauce in the basket; put both the cream cheese box and the butter in the basket; turn on the stove and put the moka pot on it; put the black bowl in the bottom drawer of the cabinet and close it; put the white mug on the left plate and put the yellow and white mug on the right plate; pick up the book and place it in the back compartment of the caddy; put the white mug on the plate and put the chocolate pudding to the right of the plate; put both the alphabet soup and the cream cheese box in the basket; put both moka pots on the stove; put the yellow and white mug in the microwave and close it.

### Limites de passos usados por Zhang et al. (2026b)

220 (Spatial), 280 (Object), 300 (Goal) e 520 (Long).

---

## 4. Métricas

### Métricas de outros papers que vamos aproveitar

| Métrica | Definição | Fonte |
|---|---|---|
| **Primeiro fechamento** | Primeiro passo em que o comando da garra passa de aberto para fechado | [2611.32206](https://arxiv.org/abs/2611.32206) |
| **Net motion** | Movimento lateral para o alvo menos movimento de volta ao ponto do treino, nas 5 primeiras ações | [2612.21161](https://arxiv.org/abs/2612.21161) |
| **Route replay** | Primeira pega ou descida a até 6 cm do ponto da demonstração e a mais de 4,5 cm do alvo | [2612.23524](https://arxiv.org/abs/2612.23524) |
| **Alcance** | A mão chega a 5 cm do lugar | [2612.32277](https://arxiv.org/abs/2612.32277) |
| **Erro constante** | Média de (posição final − alvo) | McIntyre et al., 1998 |
| **Erro variável** | Matriz de covariância dos desvios em relação à média de cada alvo, dividida por n − k (k alvos) | McIntyre et al., 1998 |
| **Eixo principal** | Autovetor do maior autovalor; precisão por bootstrap | Admiraal et al., 2003 |

O protocolo humano de 1998 usou 9 alvos por região e 20 tentativas por alvo, 180 por condição. O nosso plano usa 25 posições e 20 tentativas.

---

## 5. Ressalvas da releitura

- Alguns papers trazem números que não batem entre texto e tabela: [2611.24360](https://arxiv.org/abs/2611.24360) (deslocamento da base real), [2607.05396](https://arxiv.org/abs/2607.05396) (6 ou 10 tasks), [2509.25390](https://arxiv.org/abs/2509.25390) (número de modelos) e [2603.02139](https://arxiv.org/abs/2603.02139) (erro de translação). Confira no PDF antes de citar.
- As tabelas de resultado do LIBERO-PRO não vieram no texto extraído. Pegue os números no PDF.
- De McIntyre et al. (1997) li só o resumo. Soechting e Flanders (1989) conferi por resumos e por citações em outros trabalhos. Leia os dois antes de submeter.
- Busca em literatura não garante ineditismo.

---

## 6. Referências (BibTeX)

```bibtex
@article{mcintyre1997viewer,
  title = {Viewer-centered frame of reference for pointing to memorized targets in three-dimensional space},
  author = {McIntyre, J. and Stratta, F. and Lacquaniti, F.},
  journal = {Journal of Neurophysiology}, volume = {78}, number = {3}, pages = {1601--1618}, year = {1997}
}

@article{mcintyre1998shortterm,
  title = {Short-Term Memory for Reaching to Visual Targets: Psychophysical Evidence for Body-Centered Reference Frames},
  author = {McIntyre, J. and Stratta, F. and Lacquaniti, F.},
  journal = {Journal of Neuroscience}, year = {1998},
  url = {https://pmc.ncbi.nlm.nih.gov/articles/PMC6792850}
}

@article{admiraal2003interaction,
  title = {Interaction between gaze and pointing toward remembered visual targets},
  author = {Admiraal, M. A. and Keijsers, N. L. W. and Gielen, C. C. A. M.},
  journal = {Journal of Neurophysiology}, volume = {90}, pages = {2136--2148}, year = {2003}
}

@article{soechting1989errors,
  title = {Errors in pointing are due to approximations in sensorimotor transformations},
  author = {Soechting, J. F. and Flanders, M.},
  journal = {Journal of Neurophysiology}, year = {1989}
}

@article{schubert2019size,
  title = {Size matters: How reaching and vergence movements are influenced by the familiar size of stereoscopically presented objects},
  author = {Schubert, Rebekka S. and Jung, Maarten L. and Helmert, Jens R. and Velichkovsky, Boris M. and Pannasch, Sebastian},
  journal = {PLoS ONE}, volume = {14}, number = {11}, pages = {e0225311}, year = {2019}
}

@article{wang2024motor,
  title = {Motor biases reflect a misalignment between visual and proprioceptive reference frames},
  author = {Wang, Tianhe and Morehead, J. Ryan and Jiang, Amber and Ivry, Richard B. and Tsay, Jonathan S.},
  journal = {eLife}, volume = {13}, pages = {RP100715}, year = {2024}
}

@misc{liu2023libero,
  title = {{LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning}},
  author = {Bo Liu and Yifeng Zhu and Chongkai Gao and Yihao Feng and Qiang Liu and Yuke Zhu and Peter Stone},
  year = {2023},
  eprint = {2306.03310},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2306.03310}
}

@misc{kim2024openvla,
  title = {{OpenVLA: An Open-Source Vision-Language-Action Model}},
  author = {Moo Jin Kim and Karl Pertsch and Siddharth Karamcheti and Ted Xiao and Ashwin Balakrishna and Suraj Nair and Rafael Rafailov and Ethan Foster and Grace Lam and Pannag Sanketi and Quan Vuong and Thomas Kollar and Benjamin Burchfiel and Russ Tedrake and Dorsa Sadigh and Sergey Levine and Percy Liang and Chelsea Finn},
  year = {2024},
  eprint = {2406.09246},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2406.09246}
}

@misc{intelligence2025pi05,
  title = {{$π_{0.5}$: a Vision-Language-Action Model with Open-World Generalization}},
  author = {{Physical Intelligence} and Kevin Black and Noah Brown and James Darpinian and Karan Dhabalia and Danny Driess and Adnan Esmail and Michael Equi and Chelsea Finn and Niccolo Fusai and Manuel Y. Galliker and Dibya Ghosh and Lachy Groom and Karol Hausman and Brian Ichter and Szymon Jakubczak and Tim Jones and Liyiming Ke and Devin LeBlanc and Sergey Levine and Adrian Li-Bell and Mohith Mothukuri and Suraj Nair and Karl Pertsch and Allen Z. Ren and Lucy Xiaoyang Shi and Laura Smith and Jost Tobias Springenberg and Kyle Stachowicz and James Tanner and Quan Vuong and Homer Walke and Anna Walling and Haohuan Wang and Lili Yu and Ury Zhilinsky},
  year = {2025},
  eprint = {2504.16054},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2504.16054}
}

@misc{zhang2025grounding,
  title = {{Grounding Actions in Camera Space: Observation-Centric Vision-Language-Action Policy}},
  author = {Tianyi Zhang and Haonan Duan and Haoran Hao and Yu Qiao and Jifeng Dai and Zhi Hou},
  year = {2025},
  eprint = {2508.13103},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2508.13103}
}

@misc{zhang2025spinbench,
  title = {{SpinBench: Perspective and Rotation as a Lens on Spatial Reasoning in VLMs}},
  author = {Yuyou Zhang and Radu Corcodel and Chiori Hori and Anoop Cherian and Ding Zhao},
  year = {2025},
  eprint = {2509.25390},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2509.25390}
}

@misc{zhou2025liberopro,
  title = {{LIBERO-PRO: Towards Robust and Fair Evaluation of Vision-Language-Action Models Beyond Memorization}},
  author = {Xueyang Zhou and Yangming Xu and Guiyao Tie and Yongchao Chen and Guowen Zhang and Duanfeng Chu and Pan Zhou and Lichao Sun},
  year = {2025},
  eprint = {2510.03827},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2510.03827}
}

@misc{fei2025liberoplus,
  title = {{LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models}},
  author = {Senyu Fei and Siyin Wang and Junhao Shi and Zihao Dai and Jikun Cai and Pengfang Qian and Li Ji and Xinzhe He and Shiduo Zhang and Zhaoye Fei and Jinlan Fu and Jingjing Gong and Xipeng Qiu},
  year = {2025},
  eprint = {2510.13626},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2510.13626}
}

@misc{xue2026rethinking,
  title = {{Rethinking Camera Choice: An Empirical Study on Fisheye Camera Properties in Robotic Manipulation}},
  author = {Han Xue and Nan Min and Xiaotong Liu and Wendi Chen and Yuan Fang and Jun Lv and Cewu Lu and Chuan Wen},
  year = {2026},
  eprint = {2603.02139},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2603.02139}
}

@misc{grant2026features,
  title = {{Not All Features Are Created Equal: A Mechanistic Study of Vision-Language-Action Models}},
  author = {Bryce Grant and Xijia Zhao and Peng Wang},
  year = {2026},
  eprint = {2603.19233},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2603.19233}
}

@misc{yang2026understanding,
  title = {{Understanding the Impact of Geometric Foundation Models on Vision-Language-Action Models}},
  author = {Yurou Yang and Muyuan Lin and Roberto Martin-Martin and Martin Labrie and Shreekant Gayaka and Cheng-Hao Kuo and Luca Carlone},
  year = {2026},
  eprint = {2605.24642},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2605.24642}
}

@misc{wang2026imitation,
  title = {{Imitation Learning for Robot Assistance in Open Surgery: A Multi-Policy Evaluation on Suture Following}},
  author = {Xucheng Wang and Zhizhou Yang and Xiaoman Zhang and Sung Eun Kim and Romain Hardy and Pranav Rajpurkar},
  year = {2026},
  eprint = {2605.28736},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2605.28736}
}

@misc{min2026looks,
  title = {{Why Far Looks Up: Probing Spatial Representation in Vision-Language Models}},
  author = {Cheolhong Min and Jaeyun Jung and Daeun Lee and Hyeonseong Jeon and Yu Su and Jonathan Tremblay and Chan Hee Song and Jaesik Park},
  year = {2026},
  eprint = {2605.30161},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2605.30161}
}

@misc{tang2026moving,
  title = {{The Moving Eye: Enhancing VLA Spatial Generalization via Hybrid Dynamic Data Collection}},
  author = {Jincheng Tang and Yilong Zhu and Zhengyuan Xie and Jiang-Jiang Liu and Jiaxing Zhang},
  year = {2026},
  eprint = {2607.02322},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2607.02322}
}

@misc{li2026fixed,
  title = {{From Fixed to Free Cameras: Calibration-Free View-Robust Vision-Language-Action Model}},
  author = {Wenhao Li and Xueying Jiang and Quanhao Qian and Deli Zhao and Shijian Lu and Gongjie Zhang and Ran Xu},
  year = {2026},
  eprint = {2607.05396},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2607.05396}
}

@misc{lee2026like,
  title = {{See like a Robot: Robot-Centric Pointmaps for VLA Models}},
  author = {Byungkun Lee and Dongyoon Hwang and Dongjin Kim and Hojoon Lee and Hyunseung Kim and Jaegul Choo and Minho Park},
  year = {2026},
  eprint = {2607.11498},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2607.11498}
}

@misc{huang2026crossview,
  title = {{Cross-View Action Consistency for Camera-Robust Vision-Language-Action Policies}},
  author = {Bingqi Huang and Bingchuan Wei and Xuan Wang and Yingkai Cai and Zhaokui Wang},
  year = {2026},
  eprint = {2608.06965},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2608.06965}
}

@misc{zhang2026liberomax,
  title = {{LIBERO-MAX: Do Robot Policies Adapt When the World Changes?}},
  author = {Yunbei Zhang and Zijian Jin and Yuanzhe Liu and Janet Wang and Xilun Zhang and Yuyou Zhang and Zhenyu Zhang and Daoan Zhang and Shuaicheng Niu and Gen Li and Jianfei Yang and Jihun Hamm and Ismini Lourentzou and Weirui Ye and Bo Liu and Peter Stone and Marco Pavone},
  year = {2026},
  eprint = {2609.36518},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2609.36518}
}

@misc{jiang2026encoded,
  title = {{Encoded but Not in Control: Revealing the Grounding Gap in Vision-Language Robot Policies}},
  author = {Shaohan Jiang and Jiahang Cao and Qiduo He and Fengting Deng and Kun Wu and Jingkai Sun and Jiaxu Wang and Qiang Zhang and Qihao Zheng and Chunfeng Song and Ping Luo and Andrew F. Luo},
  year = {2026},
  eprint = {2610.06235},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2610.06235}
}

@misc{zou2026seeing,
  title = {{Seeing Depth but Choosing Cues in Vision-Language Models}},
  author = {Zhengtao Zou and Pekka Marttinen},
  year = {2026},
  eprint = {2610.17976},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2610.17976}
}

@misc{cui2026liberorig,
  title = {{LIBERO-RIG: A Hardware-Setup Robustness Benchmark for Vision-Language-Action Models}},
  author = {Andrea Yaoyun Cui and Hanyu Wang and Xinyi Wang and Bangzheng Li and Lin Zhang and Zhenggang Tang and Shyamal Buch and Dejia Xu and Matthew Tancik},
  year = {2026},
  eprint = {2610.18843},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2610.18843}
}

@misc{jacobs2026phenomenology,
  title = {{A Phenomenology of Neural Geometry in Vision-Language-Action Models}},
  author = {Mozes Jacobs and Aiden Swann and Mathilde Papillon and Siddharth Boppana and Fenil R. Doshi and Usha Bhalla and Thomas Icard and Matt Feiszli and Thomas McGrath and Vasudev Shyam and Demba Ba and Leon Bergen and Nina Miolane and Owen Lewis and Jack Merullo and Ekdeep Singh Lubana and Atticus Geiger and Matthew Kowal and Thomas Fel},
  year = {2026},
  eprint = {2610.20840},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2610.20840}
}

@misc{li2026towards,
  title = {{Towards Pose-Robust Few-Shot Vision-Language-Action Models}},
  author = {Wenhao Li and Zhongyi Han and Yuhao Wei and Liang Han and Yilong Yin and Liqiang Nie},
  year = {2026},
  eprint = {2611.24360},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2611.24360}
}

@misc{lyu2026homeward,
  title = {{Homeward: No Place Like the Training View}},
  author = {Mingyang Lyu and Yinqian Sun and Gongce Cao and Guobin Shen and Yuhao Zhang and Lu Jia and Chenfei Yan and Qian Zhang and Pin Lyu and Chen Gao and Bo Wang},
  year = {2026},
  eprint = {2611.24455},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2611.24455}
}

@misc{zhang2026seeing,
  title = {{Seeing Is Not Reaching: Instruction Shortcuts Override Visual Grounding in Vision-Language-Action Models}},
  author = {Qing Zhang and Xuesong Li and Zhaoyuan Yang and Changlin Song and Xinyu Tian and Jing Zhang},
  year = {2026},
  eprint = {2611.32206},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2611.32206}
}

@misc{vo2026camera,
  title = {{The Camera Changes the Image, Not the Physics: Learning Robot Policies from View-Independent Consequences}},
  author = {Tuan Van Vo and Anamika J H and Ian Reid},
  year = {2026},
  eprint = {2612.05956},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2612.05956}
}

@misc{shen2026vlas,
  title = {{Which VLAs Learn a Grasp That Transfers to New Object Positions?}},
  author = {Zhengcheng Shen and Florian Fleckner and Jiaming Wang and Van Minh Do and Volodymyr Shcherbyna and Huajian Zeng and Jens Lambrecht and Linh Kastner},
  year = {2026},
  eprint = {2612.21161},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2612.21161}
}

@misc{shen2026minutes,
  title = {{A Few Minutes of Robot Motion Make Location Words Usable for a VLA}},
  author = {Zhengcheng Shen and Florian Fleckner and Volodymyr Shcherbyna and Jiaming Wang and Jens Lambrecht and Linh Kästner},
  year = {2026},
  eprint = {2612.23524},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2612.23524}
}

@misc{deng2026shiftback,
  title = {{ShiftBack: Coordinated Spatial and Visual Correction for Imitation-Learned Robot Manipulation}},
  author = {Xinjian Deng and Zhixiang Wang and Yifeng Zhang and Jingsong Liang and Shizhe Zhang and Zhenxi Dai and Maurice Alexander Purnawan and Junkai Lu and Yuhong Cao and Chengyang He and Guillaume Sartoretti},
  year = {2026},
  eprint = {2612.32225},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2612.32225}
}

@misc{elseiagy2026instruction,
  title = {{Instruction Following or Behavior Selection? An Empirical Study of $π_{0.5}$ on LIBERO}},
  author = {Mohammed Elseiagy and Wenchao Li},
  year = {2026},
  eprint = {2612.32277},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2612.32277}
}

@misc{wang2026selffulfilling,
  title = {{Self-Fulfilling Views: Robot Policies Act Where They Look, Not on What They See}},
  author = {Chongyi Wang and Jianing Liang and Jiacheng Qv and Jiarui Zhu and Xiaoting Ye and Hengyang Zhou and Yipeng Yu and Jian Huang},
  year = {2026},
  eprint = {2612.35085},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2612.35085}
}

@misc{lin2026outcome,
  title = {{Outcome-Conditioned End-Effector Geometry Across Vision-Language-Action Policies}},
  author = {Xingyu Lin and Zhuang Li and Zhongrun Wu and Shouquan Zhou and Dehui Du},
  year = {2026},
  eprint = {2609.21659},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2609.21659}
}
```
