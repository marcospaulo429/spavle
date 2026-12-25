"""uso: python src/smol_treinar.py <passos> <lote> [--semente N] [--teste] [--cpu]. Vistas iguais as do modo 'varias'."""
import sys, json, time, math, threading, queue
from smol_modelo import *
from safetensors.torch import save_file
passos, lote = int(sys.argv[1]), int(sys.argv[2]); teste = "--teste" in sys.argv; dev = "cpu" if "--cpu" in sys.argv else "cuda"; SEM = int(sys.argv[sys.argv.index("--semente")+1]) if "--semente" in sys.argv else 42
D = RAIZ/"dados/fase2"; Z = [np.load(D/f"{i}.npz") for i in range(10)]; I = [np.load(D/f"{i}_img.npy", mmap_mode="r") for i in range(10)]; J = [json.loads((D/f"{i}.json").read_text()) for i in range(10)]
lo, hi = norma(); ACT = [(z["acao"]-lo)/(hi-lo+1e-6)*2-1 for z in Z]; DEMO = [z["demo"] for z in Z]; TK = [tokens(j["instrucao"]) for j in J]; IDX = np.array([(t, k) for t in range(10) for k in range(len(ACT[t]))])
def lotes(seed):
    r = np.random.default_rng(seed)
    while True:
        p = r.permutation(len(IDX))
        for i in range(0, len(p)-lote+1, lote):
            im = np.empty((lote, 224, 224, 3), np.uint8); ac = np.zeros((lote, H, 32), np.float32)
            for n, (t, k) in enumerate(IDX[p[i:i+lote]]):
                im[n] = I[t][k, r.integers(5)]; d = DEMO[t][k:k+H]; fim = int((d == d[0]).sum()); x = ACT[t][k:k+fim]; ac[n, :fim, :7] = x
                if fim < H: ac[n, fim:, :7] = (0-lo)/(hi-lo+1e-6)*2-1; ac[n, fim:, 6] = x[-1, 6]      # fim da demo: parado, garra mantida
            q = IDX[p[i:i+lote], 0]; yield im, ac, np.stack([TK[t][0] for t in q]), np.stack([TK[t][1] for t in q])
def fila(g, n=8):
    q = queue.Queue(n)
    def enche():
        try:
            for x in g: q.put(x)
        except BaseException as e: q.put(e)
    threading.Thread(target=enche, daemon=True).start()
    while True:
        x = q.get()
        if isinstance(x, BaseException): raise x
        yield x
torch.manual_seed(SEM); m = modelo(RAIZ/"checkpoints/smolvla_base/model.safetensors", dev); m.train(); P = [p for p in m.parameters() if p.requires_grad]; print("treinaveis", sum(p.numel() for p in P), "de", sum(p.numel() for p in m.parameters()), {p.dtype for p in P}, flush=True)
opt = torch.optim.AdamW(P, lr=1e-4, betas=(.9, .95), eps=1e-8, weight_decay=1e-10); aq = min(1000, passos//10+1); lr = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: (s+1)/aq if s < aq else .025+.975*.5*(1+math.cos(math.pi*(s-aq)/max(passos-aq, 1))))
sai = RAIZ/"runs/exp5_smolvla"/("teste" if teste else f"treino_s{SEM}_{passos}"); sai.mkdir(parents=True, exist_ok=True); g = fila(lotes(SEM)); L = []; t0 = time.time()
for s in range(passos):
    im, ac, tk, mk = next(g); b = lambda x: torch.as_tensor(x, device=dev)
    with torch.autocast(dev, torch.bfloat16, enabled=dev == "cuda"): l = m([imagem(im, dev, True)], [torch.ones(lote, dtype=torch.bool, device=dev)], b(tk), b(mk), torch.zeros(lote, 32, device=dev), b(ac))[..., :7].mean()
    l.backward(); torch.nn.utils.clip_grad_norm_(P, 10.); opt.step(); lr.step(); opt.zero_grad(set_to_none=True); L.append(l.detach())
    if s == 2: t0 = time.time()
    if (s+1) % (2 if teste else 100) == 0:
        v = float(torch.stack(L).mean()); L = []; assert math.isfinite(v); print(json.dumps(dict(passo=s+1, loss=round(v, 4), s_por_passo=round((time.time()-t0)/max(s-2, 1), 3), pico_gb=round(torch.cuda.max_memory_allocated()/1e9, 1) if dev == "cuda" else None)), flush=True)
    if s+1 == passos or (not teste and (s+1) % 10000 == 0): save_file({"model."+k: v.detach().cpu().contiguous().clone() for k, v in m.state_dict().items()}, str(sai/f"passo_{s+1}.safetensors"))
print("TREINO_OK")
