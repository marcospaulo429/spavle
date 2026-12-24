#!/bin/bash
# Experimentos 1 (+-45 graus, dois treinos) e 2 (modelo de uma vista, 10 objetos). Definicoes em docs/proximos_experimentos.md.
cd "$(dirname "$0")/.."; T=runs/fase2
O="butter milk salad_dressing ketchup bbq_sauce orange_juice alphabet_soup chocolate_pudding cream_cheese tomato_sauce"
bloco() { # nome, checkpoint, prefixo das configs, pasta de log
  mkdir -p $4; envs/openpi/bin/python -u src/fase2_servidor.py $2 6011 > $4/servidor.log 2>&1 & S=$!
  until grep -q PRONTO $4/servidor.log; do kill -0 $S 2>/dev/null || { echo "FALHA servidor $1"; return 1; }; sleep 2; done
  for o in $O; do envs/oft/bin/python src/rodar.py configs/$3_$o.json > $4/$o.log 2>&1 && echo "FIM $1 $o $(date)" || echo "FALHA $1 $o"; done
  kill $S; wait $S 2>/dev/null
}
bloco s42 $T/1_treino_varias/params_15000 e1_s42 runs/exp1_45/s42
bloco s43 $T/1_treino_varias_s43/params_15000 e1_s43 runs/exp1_45/s43
bloco uma $T/1_treino_uma/params_15000 e2 runs/exp2_uma
echo EXP12_FIM
