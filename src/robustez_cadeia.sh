#!/bin/bash
# Espera a Fase 2 e roda a robustez, um processo de GPU por vez. Uma parte que falha nao derruba as outras.
cd "$(dirname "$0")/.."; F=runs/robustez; mkdir -p $F; P=envs/openpi/bin/python; O=envs/oft/bin/python
while pgrep -f src/fase2_cadeia.sh >/dev/null; do sleep 15; done
roda() { $O src/rodar.py configs/$1.json > $F/$1.log 2>&1 && echo "FIM $1 $(date)" || echo "FALHA $1"; }
serve() { L=$F/servidor_$2.log; $P -u src/fase2_servidor.py $1 6011 > $L 2>&1 & S=$!
  until grep -q PRONTO $L; do kill -0 $S 2>/dev/null || { echo "FALHA servidor $2"; return 1; }; sleep 2; done; }
para() { kill $S; wait $S 2>/dev/null; }
for o in tomato_sauce butter cream_cheese; do roda r_roteiro_$o; done
if serve runs/fase2/1_treino_varias/params_15000 s42; then
  for c in r_tomato_sauce r_mao_mais10 r_mao_menos10 r_mao_mais5 r_mao_menos5 r_butter r_cream_cheese; do roda $c; done; para
fi; echo PARTE1_OK
CK=runs/fase2/1_treino_varias_s43/params_15000
[ -d $CK ] || $P src/fase2_treinar.py varias 15000 32 --semente 43 > $F/treino_s43.log 2>&1 || echo "FALHA treino s43"
[ -d $CK ] && serve $CK s43 && { roda r_s43_alphabet_soup; roda r_s43_tomato_sauce; para; }
echo ROBUSTEZ_FIM
