# Robustez do giro (π0.5 `varias`)

Definições em `docs/plano.md`, fixadas antes dos dados (commit dfdb0c7). Dados brutos: `runs/robustez/`. 144 execuções por ângulo ou ponto.

## 1. Outros objetos: inclinação do eixo da mancha contra o ângulo da câmera

| Objeto | Centro (x, y) m; grade | Inclinação [IC 95%] | Pelo critério | Com o alvo na posição atual |
|---|---|---|---|---|
| alphabet soup (Fase 2) | −0,12; −0,24; ±5 cm | 0,98 [0,35; 1,64] | gira | 0,61 [0,40; 0,84], parcial |
| **butter** | −0,12; −0,24; ±5 cm | **0,98 [0,64; 1,29]** | **gira** | 0,78 [0,44; 1,09], gira |
| **tomato sauce** | 0,05; −0,10; ±2,5 cm | **0,49 [−1,18; 1,25]** | **impreciso** | 0,76 [−0,44; 1,55], impreciso |
| **cream cheese** | 0,05; −0,10; ±2,5 cm | **−0,33 [−0,84; 0,23]** | **não gira** | −0,15 [−1,18; 0,78], não gira |

Eixo da mancha (alongamento) em cada ângulo da câmera:

| Objeto | −30° | −15° | 0° | +15° | +30° |
|---|---|---|---|---|---|
| butter | 4° (1,56) | 18° (1,57) | 32° (1,56) | 51° (1,64) | 62° (1,84) |
| tomato sauce | 151° (1,25) | 4° (1,67) | 4° (1,79) | 20° (1,72) | 0° (1,18) |
| cream cheese | 171° (1,95) | 176° (2,77) | 177° (2,06) | 167° (1,38) | 157° (1,38) |

- Todos os ângulos são válidos e todos os objetos são alongados em 0°. Pegou em 0°: butter 68%, tomato sauce 69%, cream cheese 83%.
- No tomato sauce, a mancha é praticamente redonda em ±30°, então o eixo ali quase não tem significado.
- No butter o giro acompanha a câmera, mas a mancha fica uns 18° além da direção dela em 0° (32° contra 13°). "Gira junto" não quer dizer "aponta para a câmera".
- **Confirmação forte: não atingida.** Exigia excluir 0 no tomato sauce, e isso não aconteceu. O treino com a semente 43 não muda essa conclusão.

**Exploratório:** os dois objetos que giram ficam no mesmo ponto da mesa, e os dois que não mostram giro ficam no outro. Mas a grade também difere (±5 contra ±2,5 cm), assim como o objeto, então não dá para saber se a causa é o lugar, a grade ou o objeto.

**Controlador:** 28 de 36 no tomato sauce (as 8 falhas são todas nas posições 6 e 7, onde o π0.5 pega cerca de 60%) e 0 de 36 em butter e cream cheese. A altura dele foi ajustada para a lata de sopa; o π0.5 pega esses dois objetos em 68% e 83% das vezes em 0°, então a grade é viável.

## 2. Outro ponto de partida da mão (alphabet soup, câmera em 0°)

| Mão em x | Linha mão-objeto | Eixo da mancha [IC 95%] | Alongamento | Pegou | Erro médio (x, y) cm |
|---|---|---|---|---|---|
| −10 cm | −61,8° | 10,4° [1,5; 20,9] | 1,93 | 24% | −3,71; −1,27 |
| −5 cm | −71,7° | 4,5° [−4,7; 14,6] | 2,41 | 42% | −1,71; −0,71 |
| 0 | −83,1° | 9,4° [−1,6; 23,0] | 1,87 | 55% | 0,95; −0,37 |
| +5 cm | −95,7° | 7,6° [−11,0; 24,1] | 1,73 | 48% | 3,73; 0,65 |
| +10 cm | −106,4° | 5,9° [−16,4; 18,4] | 1,92 | 35% | 5,40; 1,94 |

**Inclinação contra a linha (±10 cm): 0,11 [−0,25; 0,64].** Inclui 0 e exclui 1: a direção da mancha **não segue a linha mão-objeto**. Com ±5 cm: −0,16 [−1,03; 0,72].

**Exploratório:** o centro da mancha anda com a mão, cerca de 4,5 cm para cada 10 cm. O modelo não corrige totalmente um começo diferente.

## 3. Segundo treino (semente 43), concluído em 24/12

A primeira tentativa foi interrompida por volta do passo 1.300, sem checkpoint; esta recomeçou do zero, com 15.000 passos.

| Condição | Alvo na posição inicial | Alvo no fechamento | Primeiro comando |
|---|---|---|---|
| alphabet soup, ±5 cm | 0,35 [−0,22; 0,83], não gira | 0,58 [0,28; 0,83], parcial | 0,48 [−0,10; 1,28], impreciso |
| tomato sauce, ±2,5 cm | −1,32 [−2,65; 0,01], não gira | −1,23 [−2,06; −0,55], sentido contrário | 0,92 [−0,08; 2,09], impreciso |

**A confirmação forte, definida na posição inicial, falhou nos dois objetos.** O 0,98 da lata no primeiro treino não se repetiu nessa medida; no fechamento, repetiu (0,61 e 0,58). O teste com os 10 objetos está em `resultados/resumo_final.md`.
