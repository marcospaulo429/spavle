# Experimentos 1 a 4 (critérios em `docs/proximos_experimentos.md`, fixados antes dos dados)

## 1. Câmera a ±45° (concluído em 24/12; 5.760 execuções)

Os modelos são ajustados em 0°, ±15° e ±30° e preveem ±45°. Erro relativo de previsão, menor é melhor.

| Modelo | 2 cm acima (principal), treino 42 | Principal, treino 43 | Fechamento, treino 42 | Fechamento, treino 43 |
|---|---|---|---|---|
| **Duas partes (fixa + câmera)** | **0,132** | **0,224** | **0,257** | **0,290** |
| Giro único | 0,297 | 0,348 | 0,414 | 0,397 |
| Só câmera | 0,705 | 0,710 | 0,967 | 0,996 |
| Só fixa | 1,070 | 1,169 | 0,864 | 0,826 |
| Duas partes − giro único [IC 95%] | [−0,35; −0,01] | [−0,30; 0,06] | [−0,33; 0,12] | [−0,32; 0,23] |

- **Pelo critério (menor erro nos dois treinos), vence "duas partes".** A vantagem sobre o giro único só exclui 0 no treino 42 e na medida principal; nos outros casos o intervalo inclui 0.
- Força média da mancha em ±45° (medida principal): observada 0,41 e 0,42; duas partes previa 0,43 e 0,46; giro único, 0,54 e 0,56.
- Ajuste só com ±45°: parte da câmera na linha de visão 0,32 nos dois treinos; parte fixa 0,22 e 0,21. Valores parecidos com os dos ângulos antigos (0,34 e 0,35; 0,24 e 0,24).
- Todos os ângulos são válidos. Pegou em +45° e −45°: 56% e 65% (treino 42); 60% e 66% (treino 43).

Reproduzir: `src/experimentos.py 1 [--fechamento]`. Brutos em `runs/exp1_45/`; checkpoints `runs/fase2/1_treino_varias{,_s43}/params_15000`.
