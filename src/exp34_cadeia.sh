#!/bin/bash
# Experimento 3 (demos redondas x compridas) e 4 (duas cameras a 90 graus). Espera a cadeia dos experimentos 1 e 2.
cd "$(dirname "$0")/.."; P=envs/openpi/bin/python
O="butter milk salad_dressing ketchup bbq_sauce orange_juice alphabet_soup chocolate_pudding cream_cheese tomato_sauce"
while pgrep -f src/exp12_cadeia.sh >/dev/null; do sleep 15; done
um() { # modo, pasta
  CK=runs/fase2/1_treino_$1/params_15000; mkdir -p $2
  [ -d $CK ] || $P src/fase2_treinar.py $1 15000 32 > $2/treino.log 2>&1 || { echo "FALHA treino $1"; return 1; }
  echo "TREINO $1 $(date)"
  $P -u src/fase2_servidor.py $CK 6011 > $2/servidor.log 2>&1 & S=$!
  until grep -q PRONTO $2/servidor.log 2>/dev/null; do kill -0 $S 2>/dev/null || { sleep 3; grep -q PRONTO $2/servidor.log 2>/dev/null && break; echo "FALHA servidor $1"; return 1; }; sleep 2; done
  for o in $O; do envs/oft/bin/python src/rodar.py configs/e34_$1_$o.json > $2/$o.log 2>&1 && echo "FIM $1 $o $(date)" || echo "FALHA $1 $o"; done
  kill $S; wait $S 2>/dev/null
}
um redonda runs/exp3_redonda
um comprida runs/exp3_comprida
for i in 0 1 2 3 4 5 6 7 8 9; do [ -f dados/fase2/${i}_img2.npy ] || envs/oft/bin/python src/fase2_dados2.py $i > runs/exp4_duas/render_$i.log 2>&1 || echo "FALHA render $i"; done
export DUAS_CAMERAS=1; um duas runs/exp4_duas
echo EXP34_FIM
