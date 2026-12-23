#!/bin/bash
# Baixa os checkpoints em revisoes fixas.
cd "$(dirname "$0")/.."
dl(){ uvx --from huggingface_hub hf download "$1" --revision "$2" --local-dir checkpoints/"$3"; }
dl openvla/openvla-7b-finetuned-libero-object 287d6cfdf12d07b1449505f66d9bf3550257e9b3 openvla-object
dl Sylvest/openvla-7b-oft-finetuned-libero-plus-mixdata a85655ec941bae6644c9fbdf62db02b9726d7cf5 oft-plus
dl declare-lab/nora-long-finetuned-libero-object 7c205efb04d628b4e9bf507f794d8d2187b5b67a nora-object
echo DL_DONE
