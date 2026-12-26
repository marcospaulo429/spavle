#!/bin/bash
# Experimento 7 (vistas de treino centradas em +30). Espera o experimento 6, renderiza, treina a receita do 'varias' e roda os 10 objetos.
cd "$(dirname "$0")/.."; P=envs/openpi/bin/python; R=runs/exp7_centro30; export DADOS=dados/centro30; mkdir -p dados/centro30
while pgrep -f src/exp6_cadeia.sh >/dev/null; do sleep 15; done
seq 0 9 | xargs -P 3 -I{} sh -c "[ -f dados/centro30/{}.json ] || envs/oft/bin/python src/centro_dados.py {} > $R/render_{}.log 2>&1"
for i in 0 1 2 3 4 5 6 7 8 9; do [ -f dados/centro30/$i.json ] || { echo "FALHA render $i"; exit 1; }; done; echo "RENDER $(date)"
CK=runs/fase2/1_treino_centro30/params_15000
[ -d $CK ] || $P src/fase2_treinar.py centro30 15000 32 > $R/treino.log 2>&1 || { echo "FALHA treino"; exit 1; }; echo "TREINO $(date)"
$P -u src/fase2_servidor.py $CK 6011 > $R/servidor.log 2>&1 & S=$!
until grep -q PRONTO $R/servidor.log; do kill -0 $S 2>/dev/null || { echo "FALHA servidor"; exit 1; }; sleep 2; done
for o in butter milk salad_dressing ketchup bbq_sauce orange_juice alphabet_soup chocolate_pudding cream_cheese tomato_sauce; do envs/oft/bin/python src/rodar.py configs/e7_$o.json > $R/$o.log 2>&1 && echo "FIM $o $(date)" || echo "FALHA $o"; done
kill $S; wait $S 2>/dev/null; echo EXP7_FIM
