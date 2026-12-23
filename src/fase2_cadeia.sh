#!/bin/bash
# Fase 2 inteira, um processo de GPU por vez. uso: bash src/fase2_cadeia.sh   (varias: treina e avalia; depois uma)
cd "$(dirname "$0")/.."; F=runs/fase2; P=envs/openpi/bin/python
for M in varias uma; do
  CK=$F/1_treino_$M/params_15000
  [ -d $CK ] || $P src/fase2_treinar.py $M 15000 32 > $F/treino_$M.log 2>&1 || { echo "FALHA treino $M"; exit 1; }
  $P -u src/fase2_servidor.py $CK 6011 > $F/servidor_$M.log 2>&1 & S=$!
  until grep -q PRONTO $F/servidor_$M.log; do kill -0 $S 2>/dev/null || { echo "FALHA servidor $M"; exit 1; }; sleep 2; done
  envs/oft/bin/python src/rodar.py configs/f2_$M.json > $F/giro_$M.log 2>&1 || { echo "FALHA giro $M"; kill $S; exit 1; }
  kill $S; wait $S 2>/dev/null; echo "FIM $M $(date)"
done
echo CADEIA_OK
