"""Serve o SmolVLA com o mesmo protocolo de fase2_servidor.py. uso: python src/smol_servidor.py <pesos.safetensors> <porta> [--cpu]"""
import sys
from multiprocessing.connection import Listener
from smol_modelo import *
dev = "cpu" if "--cpu" in sys.argv else "cuda"; mod = modelo(sys.argv[1], dev).eval(); lo, hi = norma(); srv = Listener(("127.0.0.1", int(sys.argv[2])), authkey=b"spavle"); print("PRONTO", flush=True)
while True:
    c = srv.accept()
    try:
        while True:
            im, instr, semente = c.recv(); tk, mk = tokens(instr); b = lambda x: torch.as_tensor(x[None], device=dev); z = torch.randn(1, H, 32, generator=torch.Generator().manual_seed(int(semente))).to(dev)
            with torch.no_grad(), torch.autocast(dev, torch.bfloat16, enabled=dev == "cuda"): a = mod.sample_actions([imagem(im[None], dev)], [torch.ones(1, dtype=torch.bool, device=dev)], b(tk), b(mk), torch.zeros(1, 32, device=dev), noise=z)
            a = a[0, :, :7].float().cpu().numpy(); c.send((a+1)/2*(hi-lo+1e-6)+lo)
    except EOFError: pass
