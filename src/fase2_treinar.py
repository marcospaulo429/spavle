"""uso: python src/fase2_treinar.py <uma|varias|redonda|comprida|duas|sala|centro30> <passos> <lote> [--teste] [--semente N]"""
import os, sys, time, json
os.environ.setdefault("XLA_PYTHON_CLIENT_MEM_FRACTION", "0.95"); sys.path.insert(0, "third_party/openpi/scripts")
import numpy as np, jax, jax.numpy as jnp, functools, threading, queue
from fase2_modelo import *
import train as T, openpi.training.sharding as sh, orbax.checkpoint as ocp, flax.nnx as nnx
modo, passos, lote = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); teste = "--teste" in sys.argv; SEM = int(sys.argv[sys.argv.index("--semente")+1]) if "--semente" in sys.argv else 42
D = DADOS; NT = 5 if modo == "sala" else 10; assert D.name == (modo if modo in ("sala", "centro30") else "fase2"); Z = [np.load(D/f"{i}.npz") for i in range(NT)]; I = [np.load(D/f"{i}_img.npy", mmap_mode="r") for i in range(NT)]      # sala e centro30 = receita do varias
J = [json.loads((D/f"{i}.json").read_text()) for i in range(NT)]
if not (D/"norma.json").exists():
    a = np.concatenate([z["acao"] for z in Z]); (D/"norma.json").write_text(json.dumps(dict(q01=np.quantile(a, .01, 0).tolist(), q99=np.quantile(a, .99, 0).tolist())))
lo, hi = norma(); ACT = [(z["acao"]-lo)/(hi-lo+1e-6)*2-1 for z in Z]; DEMO = [z["demo"] for z in Z]; TK = [tokens(j["instrucao"]) for j in J]
IDX = np.array([(t, k) for t in range(NT) for k in range(len(ACT[t]))])
if modo in ("redonda", "comprida"):      # experimento 3: 25 das 50 demos por objeto
    SEL = json.loads((D/"selecao_demos.json").read_text()); IDX = np.array([(t, k) for t, k in IDX if DEMO[t][k] in SEL[J[t]["objeto"]][modo]])
I2 = [np.load(D/f"{i}_img2.npy", mmap_mode="r") for i in range(10)] if modo == "duas" else None; assert (modo == "duas") == (len(CAMS) == 2); print("quadros", len(IDX), flush=True)
def lotes(seed):
    r = np.random.default_rng(seed)
    while True:
        for b in np.array_split(p := r.permutation(len(IDX)), len(IDX)//lote):
            b = b[:lote]; im = np.empty((len(CAMS), lote, 224, 224, 3), np.uint8); ac = np.zeros((lote, H, 32), np.float32); tk = np.empty((lote, NTOK), np.int32); mk = np.empty((lote, NTOK), bool)
            for n, (t, k) in enumerate(IDX[b]):
                # 'varias': vista original em 20% das vezes, orbitada em 80%. 'uma': sempre a original.
                v = 0 if modo == "uma" else r.integers(5); im[0, n] = I[t][k, v]; fim = np.searchsorted(DEMO[t][k:k+H] != DEMO[t][k], True) if (DEMO[t][k:k+H] != DEMO[t][k]).any() else len(DEMO[t][k:k+H])
                if I2: im[1, n] = I2[t][k, v]
                x = ACT[t][k:k+fim]; ac[n, :fim, :7] = x
                if fim < H: ac[n, fim:, :7] = (0-lo)/(hi-lo+1e-6)*2-1; ac[n, fim:, 6] = x[-1, 6]      # fim da demo: parado, garra mantida
                tk[n], mk[n] = TK[t]
            yield im, ac, tk, mk
def fila(g, n=8):
    q = queue.Queue(n); threading.Thread(target=lambda: [q.put(x) for x in g], daemon=True).start()
    while True: yield q.get()
cfg = config(modo, passos, lote); mesh = sh.make_mesh(1); rng = jax.random.key(SEM); r1, r2 = jax.random.split(rng)
estado, _ = T.init_train_state(cfg, r2, mesh, resume=False)
passo = jax.jit(functools.partial(T.train_step, cfg), donate_argnums=(1,))
sai = RAIZ/"runs/fase2"/("0_teste" if teste else f"1_treino_{modo}{'' if SEM == 42 else f'_s{SEM}'}"); sai.mkdir(parents=True, exist_ok=True); g = fila(lotes(SEM)); L = []; t0 = time.time()
for s in range(passos):
    im, ac, tk, mk = next(g)
    obs = M.Observation(images={c: jnp.asarray(im[j], jnp.float32)/127.5-1 for j, c in enumerate(CAMS)}, image_masks={c: jnp.ones(lote, bool) for c in CAMS}, state=jnp.zeros((lote, 32)), tokenized_prompt=jnp.asarray(tk), tokenized_prompt_mask=jnp.asarray(mk))
    estado, info = passo(r1, estado, (obs, jnp.asarray(ac))); L.append(info["loss"])
    if s == 2: t0 = time.time()
    if (s+1) % (5 if teste else 100) == 0:
        l = float(np.mean(jax.device_get(L))); L = []; m = jax.local_devices()[0].memory_stats()
        print(json.dumps(dict(passo=s+1, loss=round(l, 4), s_por_passo=round((time.time()-t0)/max(s-2, 1), 3), pico_gb=round(m["peak_bytes_in_use"]/1e9, 1))), flush=True)
    if s+1 == passos or (not teste and (s+1) % 5000 == 0):
        ocp.PyTreeCheckpointer().save((sai/f"params_{s+1}").resolve(), {"params": estado.params.to_pure_dict()}, force=True)
print("TREINO_OK")
