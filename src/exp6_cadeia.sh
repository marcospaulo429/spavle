#!/bin/bash
# Experimento 6 (sala de estar). Espera o experimento 5, renderiza as demos, treina a receita do 'varias' e roda os 5 objetos.
cd "$(dirname "$0")/.."; P=envs/openpi/bin/python; R=runs/exp6_sala; export DADOS=dados/sala; mkdir -p dados/sala
while pgrep -f src/exp5_cadeia.sh >/dev/null; do sleep 15; done
seq 0 4 | xargs -P 3 -I{} sh -c "[ -f dados/sala/{}.json ] || envs/oft/bin/python src/sala_dados.py {} > $R/render_{}.log 2>&1"
for i in 0 1 2 3 4; do [ -f dados/sala/$i.json ] || { echo "FALHA render $i"; exit 1; }; done; echo "RENDER $(date)"
CK=runs/fase2/1_treino_sala/params_15000
[ -d $CK ] || $P src/fase2_treinar.py sala 15000 32 > $R/treino.log 2>&1 || { echo "FALHA treino"; exit 1; }; echo "TREINO $(date)"
$P -u src/fase2_servidor.py $CK 6011 > $R/servidor.log 2>&1 & S=$!
until grep -q PRONTO $R/servidor.log; do kill -0 $S 2>/dev/null || { echo "FALHA servidor"; exit 1; }; sleep 2; done
for o in butter milk orange_juice alphabet_soup tomato_sauce; do envs/oft/bin/python src/sala_rodar.py configs/e6_$o.json > $R/$o.log 2>&1 && echo "FIM $o $(date)" || echo "FALHA $o"; done
kill $S; wait $S 2>/dev/null; echo EXP6_FIM
