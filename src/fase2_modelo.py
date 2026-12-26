"""pi0.5 so com a camera de cena (sem punho) e LoRA, sobre o openpi."""
import json, os, pathlib, numpy as np
RAIZ = pathlib.Path(__file__).resolve().parents[1]; DADOS = RAIZ/os.environ.get("DADOS", "dados/fase2")      # experimento 6: DADOS=dados/sala
from openpi.models import model as M, pi0_config, tokenizer
import openpi.training.config as C, openpi.training.optimizer as O, openpi.training.weight_loaders as W
CAM = "base_0_rgb"; CAMS = (CAM, "cena2_0_rgb") if os.environ.get("DUAS_CAMERAS") else (CAM,)      # experimento 4: segunda camera de cena
M.preprocess_observation.__kwdefaults__["image_keys"] = CAMS     # so uma imagem entra no modelo: menos memoria e nenhum punho
H = 10; NTOK = 32     # prompts tem poucos tokens; o resto seria so preenchimento mascarado
def config(nome, passos, lote, exp="spavle"):
    m = pi0_config.Pi0Config(pi05=True, action_horizon=H, discrete_state_input=False, paligemma_variant="gemma_2b_lora", action_expert_variant="gemma_300m_lora")
    return C.TrainConfig(name=nome, exp_name=exp, model=m, freeze_filter=m.get_freeze_filter(), ema_decay=None, batch_size=lote, num_train_steps=passos,
        lr_schedule=O.CosineDecaySchedule(warmup_steps=min(500, passos//10+1), peak_lr=5e-5, decay_steps=passos, decay_lr=5e-6),
        optimizer=O.AdamW(clip_gradient_norm=1.0), weight_loader=W.CheckpointWeightLoader(str(RAIZ/"checkpoints/pi05_base/params")))
_tok = None
def tokens(instr, n=NTOK):
    global _tok
    _tok = _tok or tokenizer.PaligemmaTokenizer(n); return _tok.tokenize(instr)
def norma():
    j = json.loads((DADOS/"norma.json").read_text()); return np.array(j["q01"], np.float32), np.array(j["q99"], np.float32)
