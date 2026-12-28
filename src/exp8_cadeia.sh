#!/bin/bash
# Experimento 8 (volta 1 do loop): duas cameras, semente 43. Mesma receita do experimento 4.
cd "$(dirname "$0")/.."; P=envs/openpi/bin/python; R=runs/exp8_duas_s43; export DUAS_CAMERAS=1
CK=runs/fase2/1_treino_duas_s43/params_15000
[ -d $CK ] || $P src/fase2_treinar.py duas 15000 32 --semente 43 > $R/treino.log 2>&1 || { echo "FALHA treino"; exit 1; }; echo "TREINO $(date)"
$P -u src/fase2_servidor.py $CK 6011 > $R/servidor.log 2>&1 & S=$!
until grep -q PRONTO $R/servidor.log; do kill -0 $S 2>/dev/null || { echo "FALHA servidor"; exit 1; }; sleep 2; done
for o in butter milk salad_dressing ketchup bbq_sauce orange_juice alphabet_soup chocolate_pudding cream_cheese tomato_sauce; do envs/oft/bin/python src/rodar.py configs/e8_duas_s43_$o.json > $R/$o.log 2>&1 && echo "FIM $o $(date)" || echo "FALHA $o"; done
kill $S; wait $S 2>/dev/null; echo EXP8_FIM
