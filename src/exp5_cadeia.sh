#!/bin/bash
# Experimento 5 (SmolVLA). Espera os experimentos 3 e 4. Mede a velocidade, fixa os passos (~11,5 h), treina, passa pela porta de entrada e so entao roda os 10 objetos.
cd "$(dirname "$0")/.."; P=envs/smolvla/bin/python; R=runs/exp5_smolvla; export HF_HUB_OFFLINE=1
while pgrep -f src/exp34_cadeia.sh >/dev/null; do sleep 15; done
LOTE=""
for l in 64 32; do $P src/smol_treinar.py 60 $l --teste > $R/velocidade_$l.log 2>&1 && { LOTE=$l; break; }; done
[ -n "$LOTE" ] || { echo "FALHA velocidade"; exit 1; }
V=$(grep s_por_passo $R/velocidade_$LOTE.log | tail -1 | sed 's/.*"s_por_passo": \([0-9.]*\).*/\1/'); N=$(python3 -c "print(max(10000, min(60000, int(41400/$V)//5000*5000)))"); echo "LOTE $LOTE VELOCIDADE $V PASSOS $N"
[ -f $R/treino_s42_$N/passo_$N.safetensors ] || $P src/smol_treinar.py $N $LOTE > $R/treino.log 2>&1 || { echo "FALHA treino"; exit 1; }
ln -sfn treino_s42_$N/passo_$N.safetensors $R/final.safetensors; echo "TREINO $(date)"
$P -u src/smol_servidor.py $R/final.safetensors 6011 > $R/servidor.log 2>&1 & S=$!
until grep -q PRONTO $R/servidor.log; do kill -0 $S 2>/dev/null || { echo "FALHA servidor"; exit 1; }; sleep 2; done
roda() { envs/oft/bin/python src/rodar.py configs/$1.json > $R/$1.log 2>&1 && echo "FIM $1 $(date)" || echo "FALHA $1"; }
roda e5p_alphabet_soup; roda e5p_butter
if envs/oft/bin/python src/porta5.py; then for o in milk salad_dressing ketchup bbq_sauce orange_juice alphabet_soup butter chocolate_pudding cream_cheese tomato_sauce; do roda e5_$o; done; else echo "FALHA porta de entrada"; fi
kill $S; wait $S 2>/dev/null; echo EXP5_FIM
