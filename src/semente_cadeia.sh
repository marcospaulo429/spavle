#!/bin/bash
# Segundo treino (semente 43), depois do experimento de origem. Mesmas definicoes da parte 3 da robustez.
cd "$(dirname "$0")/.."; F=runs/robustez; P=envs/openpi/bin/python; CK=runs/fase2/1_treino_varias_s43/params_15000
while pgrep -f src/origem_cadeia.sh >/dev/null; do sleep 15; done
[ -d $CK ] || $P src/fase2_treinar.py varias 15000 32 --semente 43 > $F/treino_s43.log 2>&1 || { echo "FALHA treino s43"; exit 1; }
$P -u src/fase2_servidor.py $CK 6011 > $F/servidor_s43.log 2>&1 & S=$!
until grep -q PRONTO $F/servidor_s43.log; do kill -0 $S 2>/dev/null || { echo "FALHA servidor s43"; exit 1; }; sleep 2; done
for c in r_s43_alphabet_soup r_s43_tomato_sauce; do envs/oft/bin/python src/rodar.py configs/$c.json > $F/$c.log 2>&1 && echo "FIM $c $(date)" || echo "FALHA $c"; done
kill $S; echo SEMENTE_FIM
