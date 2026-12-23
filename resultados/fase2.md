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
