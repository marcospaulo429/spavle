"""SmolVLA so com a camera de cena, estado zerado, 10 acoes por consulta (experimento 5). Mesmos dados e normalizacao do pi0.5."""
import json, os, pathlib, numpy as np, torch, torch.nn.functional as F
RAIZ = pathlib.Path(__file__).resolve().parents[1]; H = 10; NTOK = 48; VLM = str(RAIZ/"checkpoints/smolvlm2")
from lerobot.policies.smolvla.modeling_smolvla import VLAFlowMatching
from lerobot.policies.smolvla.configuration_smolvla import SmolVLAConfig
from safetensors.torch import load_file
def modelo(pesos, dev="cuda"):
    cfg = SmolVLAConfig(chunk_size=H, n_action_steps=5, vlm_model_name=VLM, load_vlm_weights=False, freeze_vision_encoder=False, train_expert_only=False, num_expert_layers=0, num_vlm_layers=16, expert_width_multiplier=.75, self_attn_every_n_layers=2, attention_mode="cross_attn", device="cpu")
    m = VLAFlowMatching(cfg).float(); sd = {k.removeprefix("model."): v.float() for k, v in load_file(str(pesos)).items()}
    falta, sobra = m.load_state_dict(sd, strict=False); assert not sobra and all("lm_head" in k for k in falta), (falta, sobra)      # lm_head nao participa das acoes
    return m.to(dev)
_tok = None
def tokens(instr):
    global _tok
    if _tok is None: from transformers import AutoTokenizer; _tok = AutoTokenizer.from_pretrained(VLM); _tok.padding_side = "right"
    t = _tok(instr+"\n", padding="max_length", max_length=NTOK, truncation=True); return np.array(t["input_ids"]), np.array(t["attention_mask"], bool)
def norma(): j = json.loads((RAIZ/"dados/fase2/norma.json").read_text()); return np.array(j["q01"], np.float32), np.array(j["q99"], np.float32)
def imagem(im, dev, aumenta=False):
    """uint8 (B,224,224,3) -> (B,3,512,512) em [-1,1]. Aumento equivalente ao do openpi: corte de 95%, rotacao de ate 5 graus e cor."""
    x = torch.as_tensor(im, device=dev).permute(0, 3, 1, 2).float()/255; B = len(x)
    if not aumenta: return F.interpolate(x, (512, 512), mode="bilinear", align_corners=False)*2-1
    u = lambda a, b: torch.empty(B, device=dev).uniform_(a, b); g = torch.deg2rad(u(-5, 5)); c, s = .95*torch.cos(g), .95*torch.sin(g)
    x = F.grid_sample(x, F.affine_grid(torch.stack([torch.stack([c, -s, u(-.05, .05)], 1), torch.stack([s, c, u(-.05, .05)], 1)], 1), (B, 3, 512, 512), align_corners=False), align_corners=False)
    v = lambda a: u(1-a, 1+a)[:, None, None, None]; x = x*v(.3); m = x.mean((1, 2, 3), keepdim=True); x = (x-m)*v(.4)+m; k = x.mean(1, keepdim=True); return ((x-k)*v(.5)+k).clamp(0, 1)*2-1
