#!/bin/bash
# Espera a robustez terminar e roda o experimento de origem com o modelo ja treinado.
cd "$(dirname "$0")/.."; F=runs/origem; mkdir -p $F
while pgrep -f src/robustez_cadeia.sh >/dev/null; do sleep 15; done
envs/openpi/bin/python -u src/fase2_servidor.py runs/fase2/1_treino_varias/params_15000 6011 > $F/servidor.log 2>&1 & S=$!
until grep -q PRONTO $F/servidor.log; do kill -0 $S 2>/dev/null || { echo "FALHA servidor"; exit 1; }; sleep 2; done
for o in alphabet_soup butter ketchup salad_dressing milk bbq_sauce chocolate_pudding orange_juice; do
  envs/oft/bin/python src/rodar.py configs/o_$o.json > $F/$o.log 2>&1 && echo "FIM $o $(date)" || echo "FALHA $o"
done
kill $S; echo ORIGEM_FIM
