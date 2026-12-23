"""Roda o avaliador oficial do OpenVLA sem mudar o codigo dele; so troca flash-attn por sdpa.
uso: python src/avaliador_oficial.py <tentativas por task>"""
import os, sys, runpy
n = sys.argv[1]; from cena import RAIZ
sys.path.insert(0, str(RAIZ/"third_party/openvla")); sai = RAIZ/"runs/fase1/1_preparar/oficial"; sai.mkdir(parents=True, exist_ok=True); os.chdir(sai)
import experiments.robot.openvla_utils as U; o = U.AutoModelForVision2Seq.from_pretrained
U.AutoModelForVision2Seq.from_pretrained = lambda *a, **k: o(*a, **{**k, "attn_implementation": "sdpa"})
sys.argv = ["x", "--model_family", "openvla", "--pretrained_checkpoint", str(RAIZ/"checkpoints/openvla-object"), "--task_suite_name", "libero_object", "--center_crop", "True", "--num_trials_per_task", n, "--local_log_dir", str(sai)]
runpy.run_path(str(RAIZ/"third_party/openvla/experiments/robot/libero/run_libero_eval.py"), run_name="__main__")
