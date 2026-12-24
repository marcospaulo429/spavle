"""Serve o pi0.5 treinado por socket local. uso: python src/fase2_servidor.py <pasta params> <porta>"""
import os, sys
os.environ.setdefault("XLA_PYTHON_CLIENT_PREALLOCATE", "false")
import numpy as np, jax, jax.numpy as jnp, flax.nnx as nnx
from multiprocessing.connection import Listener
from fase2_modelo import *
from openpi.shared import nnx_utils
mod = config("x", 10, 1).model.load(M.restore_params(sys.argv[1], dtype=jnp.bfloat16)); lo, hi = norma()
ag = nnx_utils.module_jit(mod.sample_actions); srv = Listener(("127.0.0.1", int(sys.argv[2])), authkey=b"spavle"); print("PRONTO", flush=True)
while True:
    c = srv.accept()
    try:
        while True:
            im, instr, semente = c.recv(); im = im if im.ndim == 4 else im[None]; assert len(im) == len(CAMS); tk, mk = tokens(instr)
            o = M.Observation(images={k: jnp.asarray(im[j:j+1], jnp.float32)/127.5-1 for j, k in enumerate(CAMS)}, image_masks={k: jnp.ones(1, bool) for k in CAMS}, state=jnp.zeros((1, 32)), tokenized_prompt=jnp.asarray(tk[None]), tokenized_prompt_mask=jnp.asarray(mk[None]))
            a = np.asarray(ag(jax.random.key(semente), o))[0, :, :7]; c.send((a+1)/2*(hi-lo+1e-6)+lo)
    except EOFError: pass
