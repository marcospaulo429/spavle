# Resultados da Fase 2 (alphabet soup, π0.5 com LoRA, sem câmera de punho)

Definições e critérios: `docs/plano.md`, fixados antes dos dados (commit 560456a). Dados brutos: `runs/fase2/`.

## Modelo `varias` (treinado com várias câmeras), 144 execuções por ângulo

| Câmera | Pegou | Sem fechar | Erro médio (x, y) cm | Alongamento [IC 95%] | Eixo da mancha [IC 95%] | Eixo da câmera | Parte do treino |
|---|---|---|---|---|---|---|---|
| −30° | 56% | 0 | 0,07; −1,23 | 1,34 [1,08; 1,87] | 145,4° [116,8; 180,8] | 163,3° | 0,16 |
| −15° | 59% | 0 | 0,64; −0,45 | 1,57 [1,21; 2,27] | 177,7° [163,9; 192,8] | 178,3° | 0,24 |
| 0° | 55% | 6 | 0,95; −0,37 | 1,87 [1,47; 2,89] | 9,4° [−1,6; 23,0] | 13,3° | 0,33 |
| +15° | 53% | 4 | 0,84; −0,13 | 2,19 [1,69; 3,01] | 23,7° [5,9; 33,4] | 28,3° | 0,38 |
| +30° | 40% | 12 (e 1 longe) | 1,16; −0,55 | 1,71 [1,12; 3,32] | 32,8° [12,8; 85,5] | 43,3° | 0,41 |

p95 do alongamento para erro redondo: 1,24 a 1,25. Os cinco ângulos são válidos (127 pares comuns).

**Medida principal: inclinação 0,98 [0,35; 1,64].** Exclui 0 e inclui 1: pelo critério fixado, **a mancha gira com a câmera**. A regra da parte do treino (0,50) não dispara em nenhum ângulo.

### Sensibilidades previstas
| Análise | Inclinação [IC 95%] | Leitura pelo critério |
|---|---|---|
| Primeiro comando de fechar | 0,86 [0,10; 1,81] | gira |
| Posição do alvo no instante do fechamento | 0,61 [0,40; 0,84] | giro **parcial** (exclui 0 e 1) |

### Verificações exploratórias (decididas depois de ver os dados)
- Tirando um ângulo por vez: 0,77 a 1,22, sempre com intervalo acima de 0. Tirando uma posição por vez: 0,76 a 1,06.
- Em 20 a 28% das execuções o alvo já tinha andado mais de 0,5 cm quando a garra fechou. Só com as demais: 0,58 [0,34; 0,75], 64 pares. É um subconjunto escolhido por algo que o próprio erro influencia; não substitui a medida principal.

### O que se pode e o que não se pode dizer
- Sustentado por todas as análises: parte do erro acompanha a câmera. Base, linha mão-objeto e ponto do treino não mudaram entre os ângulos.
- Em aberto: se o giro é total (perto de 1) ou parcial (perto de 0,6). Depende de como se trata o alvo empurrado.
- Em −30° a mancha é quase redonda (o intervalo do alongamento inclui o valor de erro redondo), então o eixo ali é mal definido.
- Vale para um objeto, um modelo e uma semente de treino.

Reproduzir: `python src/resumir.py runs/fase2/2_giro_varias [--comando|--atual]` e `python src/explorar_f2.py runs/fase2/2_giro_varias`.

## Modelo `uma` (treinado só com a câmera original), 144 execuções por ângulo

| Câmera | Pegou | Sem fechar / longe | Erro médio (x, y) cm | Alongamento [IC 95%] | Eixo da mancha [IC 95%] | Eixo da câmera | Parte do treino |
|---|---|---|---|---|---|---|---|
| −15° | 15% | 5 / 1 | 2,83; −3,62 | 2,70 [2,16; 4,00] | 21,3° [6,6; 31,0] | 178,3° | 0,24 |
| −5° | 17% | 11 / 3 | 4,03; −1,71 | 2,71 [2,10; 3,95] | 27,7° [13,8; 39,0] | 8,3° | 0,39 |
| 0° | 17% | 12 / 0 | 2,28; −0,70 | 2,18 [1,43; 3,73] | 9,6° [−7,2; 18,2] | 13,3° | **0,59** |
| +5° | 20% | 2 / 0 | 1,42; 0,10 | 2,15 [1,62; 2,87] | 14,6° [5,1; 28,3] | 18,3° | **0,55** |
| +15° | 8% | 7 / 0 | −0,38; 1,91 | 3,76 [2,62; 5,31] | 22,6° [17,3; 28,3] | 28,3° | 0,42 |

**Medida principal: inclinação 0,17 [−0,26; 0,73]** (113 pares). Inclui 0 e exclui 1: pelo critério, **não gira**. Sensibilidades: primeiro comando 0,41 [0,01; 0,90] (parcial, no limite); posição atual do alvo 0,21 [−0,22; 0,63] (não gira).

**A regra da parte do treino (0,50 ou mais) dispara** em 0° e +5°: com uma câmera só, mais da metade do erro aponta para o ponto do treino. No `varias`, em 0°, são 0,33.

### Comparação prevista entre os dois modelos (só 0° e ±15°)
| Análise | `varias` | `uma` | Diferença [IC 95%] |
|---|---|---|---|
| Principal | 0,63 [−0,50; 1,46] | 0,28 [−0,17; 0,80] | 0,35 [−0,95; 1,32] |
| Primeiro comando | 0,56 [0,09; 1,14] | 0,44 [0,04; 0,93] | 0,11 [−0,54; 0,82] |
| Alvo atual | 0,45 [−0,10; 0,77] | 0,26 [−0,16; 0,64] | 0,19 [−0,43; 0,70] |

**Não há diferença demonstrada entre os modelos.** Um passa no critério e o outro não, mas isso não prova que sejam diferentes. O resultado do `varias` depende dos ângulos de ±30°; só com ±15° ele é impreciso.

### Exploratório
O erro médio do `uma` anda bastante com a câmera: de (2,8; −3,6) cm em −15° para (−0,4; 1,9) cm em +15°. No `varias`, nos mesmos ângulos, vai de (0,6; −0,5) para (0,8; −0,1). É um desvio do centro da mancha, não um giro dela.

Reproduzir a comparação: `python src/comparar.py runs/fase2/2_giro_varias runs/fase2/2_giro_uma 0,-15,15`.
