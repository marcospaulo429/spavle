# Resultados da Fase 1 (alphabet soup)

## Passo 1: medição
- Avaliador oficial do OpenVLA: 10 de 10 na alphabet soup (demais tasks não concluídas).
- Controlador: 36 de 36 pegas; fecha a 1,2 mm do alvo.
- Demos humanas: mancha já alongada nos 10 objetos (1,7 a 3,8); na alphabet soup, 3,2 com eixo em 9°.

## Passo 2: direção, OpenVLA (sem punho, determinístico), câmera original, 144 execuções

| Pegou | Sem fechar | Longe (>15 cm) | Erro médio (x, y) cm | Alongamento [IC 95%] | p95 do erro redondo | Eixo [IC 95%] | R² da pose | Parte do treino |
|---|---|---|---|---|---|---|---|---|
| 15% | 9 | 6 | 2,93; −0,57 | 2,10 [1,36; 3,74] | 1,25 | 6,6° [−6,9; 16,7] | 0,11 | **0,49** (g = 0,81) |

**Pelo critério fixado: alongada** (acima de 1,5, e o intervalo fica acima do esperado para erro redondo). A parte do treino, 0,49, fica logo abaixo do limite de 0,50 para mudar o foco: não dispara a regra, mas é praticamente empate. Com g = 0,81, quando o alvo se desloca, o modelo compensa só uns 20% do deslocamento e continua indo quase para o ponto do treino. O eixo (7°) também fica perto do das demos (9°) e do da câmera (13°), então não separa as hipóteses.

## Passo 3: triagem, OpenVLA com câmera girada, 20 execuções por ângulo

| Ângulo | Pegou | Sem fechar | Longe (>15 cm) | Erro médio (x, y) cm | Alongamento [IC 95%] | Eixo [IC 95%] | Parte do treino |
|---|---|---|---|---|---|---|---|
| +15° | 5% (1 de 20) | 1 | 0 | 2,71; −0,22 | 1,92 [1,20; 7,66] | 45,2° [−20; 115] | 0,58 |
| +30° | 0% | 7 | 1 | 4,09; 3,79 | 2,67 [1,45; indefinido] | 42,3° [0,5; 71,7] | 0,30 |

O modelo quase não pega com a câmera girada, e a 30° deixa de fechar em 7 de 20. O n é pequeno demais para falar de eixo. **Não serve para o giro completo**; quem decide é o π0.5 da Fase 2.

## Passo 4: giro, OFT-Plus (com câmera de punho), 144 execuções por ângulo

| Ângulo | Pegou | Longe (>15 cm) | Erro médio (x, y) cm | Alongamento [IC 95%] | Eixo [IC 95%] | R² da pose | Parte do treino |
|---|---|---|---|---|---|---|---|
| 0° | 68% | 3 | 0,83; −0,55 | 2,85 [1,82; 4,31] | 31,5° [7,5; 43,3] | 0,26 | 0,30 |
| +30° | 53% | 2 | 2,24; −0,94 | 3,03 [2,01; 4,46] | 26,9° [8,8; 37,5] | 0,28 | 0,23 |

Coeficiente de giro: **−0,08 [−0,39; 0,35]** (140 pares). Exclui 1, inclui 0. As duas análises de sensibilidade dão −0,04 e −0,05, com a mesma conclusão.

**Decisão pelo critério fixado:** alongada, mas não gira: inconclusivo por causa da câmera de punho. Segue para a Fase 2.
O erro médio mudou com a câmera (cerca de 1,5 cm a mais, para longe da base), mas isso não era o critério; é exploratório.
