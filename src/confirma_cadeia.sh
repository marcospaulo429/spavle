#!/bin/bash
# Depois do segundo treino e dos seus dois testes, roda os 9 objetos restantes com a semente 43.
cd "$(dirname "$0")/.."; F=runs/origem_s43; mkdir -p $F; CK=runs/fase2/1_treino_varias_s43/params_15000
while pgrep -f src/semente_cadeia.sh >/dev/null; do sleep 15; done
[ -d $CK ] || { echo "FALHA sem checkpoint s43"; exit 1; }
envs/openpi/bin/python -u src/fase2_servidor.py $CK 6011 > $F/servidor.log 2>&1 & S=$!
until grep -q PRONTO $F/servidor.log; do kill -0 $S 2>/dev/null || { echo "FALHA servidor"; exit 1; }; sleep 2; done
for o in butter ketchup salad_dressing milk bbq_sauce chocolate_pudding orange_juice alphabet_soup cream_cheese; do
  envs/oft/bin/python src/rodar.py configs/o43_$o.json > $F/$o.log 2>&1 && echo "FIM $o $(date)" || echo "FALHA $o"
done
kill $S; echo CONFIRMA_FIM
