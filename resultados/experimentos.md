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

## 2. Modelo treinado com uma vista só (concluído em 25/12; 7.200 execuções, todas presentes)

| Medida | Uma vista | `varias` 42 | `varias` 43 |
|---|---|---|---|
| **`g` na linha de visão (principal, 2 cm acima)** | **0,31 [0,19; 0,42]** | 0,34 [0,27; 0,40] | 0,35 [0,28; 0,42] |
| `g` de lado | **0,35 [0,22; 0,44]** | 0,00 [−0,05; 0,04] | −0,04 [−0,09; 0,03] |
| Giro comum, 2 cm acima | 0,64 [0,38; 0,96] | 0,58 [0,46; 0,70] | 0,58 [0,44; 0,74] |
| `g` na linha de visão, fechamento | 0,24 [0,10; 0,37] | 0,35 [0,27; 0,43] | 0,35 [0,27; 0,42] |
| Giro comum, fechamento | 0,30 [0,04; 0,64] | 0,60 [0,42; 0,74] | 0,52 [0,34; 0,66] |

- **Critério atingido:** `g` exclui 0, então o efeito não depende de treinar com várias vistas. Diferença pareada para os `varias`: −0,03 [−0,18; 0,11] e −0,05 [−0,19; 0,11].
- **Ressalva importante:** aqui a parte da câmera não aponta para a linha de visão. A parte de lado é igualmente grande, o que põe o eixo uns 24° fora dela. A explicação por profundidade não basta para este modelo.
- **Contexto:** fora da vista de treino ele quase não pega (57% em 0°; 7%, 7%, 17% e 0% em −30°, −15°, +15° e +30°) e erra por 3 a 10 cm em média. O erro com a câmera girada mistura imprecisão com não reconhecer a vista.
- **Ausentes:** lata, milk e bbq sauce em +30° têm menos de 100 fechamentos válidos (88, 90 e 70) e ficam fora. Ketchup e milk têm só 28 a 75 amostras em −15° e −30° na medida principal, porque muitas vezes o objeto já se moveu.
- **Exploratório (`src/conferir_exp2.py`):** exigir 50, 72 ou 100 amostras não muda `g` (0,32 a 0,33 na linha, 0,36 de lado). Só até ±15°, `g` é 0,42 [0,20; 0,62] na linha e 0,15 [−0,04; 0,30] de lado: o desvio vem sobretudo dos ângulos mais distantes do treino.

## 3. Demonstrações sem direção x com direção (concluído em 25/12; 14.400 execuções, todas presentes e todos os ângulos válidos)

Dois treinos π0.5 (semente 42), 25 demos por objeto, casados em tamanho da mancha, erro médio e duração.

| Medida | `redonda` (sem direção) | `comprida` (com direção) | Diferença |
|---|---|---|---|
| **Parte fixa `f`, 2 cm acima (principal)** | 0,13 [0,06; 0,20] | 0,22 [0,12; 0,29] | **−0,09 [−0,17; 0,02]** |
| Parte da câmera `g`, 2 cm acima | 0,39 [0,29; 0,49] | 0,37 [0,30; 0,43] | 0,02 [−0,08; 0,11] |
| `f`, fechamento | 0,24 [0,13; 0,33] | 0,27 [0,17; 0,36] | −0,04 [−0,14; 0,06] |
| `g`, fechamento | 0,33 [0,24; 0,41] | 0,33 [0,25; 0,40] | −0,00 [−0,08; 0,08] |

- **Pelo critério, não demonstrado:** o intervalo da diferença em `f` inclui 0. A tendência vai no sentido previsto, mas não sustenta que a parte fixa vem das demos.
- `g` não mudou de forma detectável, como previsto. É mais uma repetição da parte da câmera, em dois treinos novos.
- Mesmo sem direção nas demos, sobra uma parte fixa que exclui 0. Ela não vem só da forma da mancha das demos.
- Por objeto (descritivo): `f` cai pelo menos 0,09 em butter, ketchup, chocolate pudding, bbq sauce e orange juice; quase não muda ou sobe nos outros cinco.
- Limites: os conjuntos têm 13 a 18 demos em comum, a lata e o tomato sauce não ficaram totalmente redondos, e há um treino por grupo.
- Resultados parciais foram vistos antes do fim (um modelo inteiro e 4 objetos do outro), a pedido. O critério, a medida e o número de execuções não mudaram.

Reproduzir: `src/experimentos.py 3 [--fechamento]`, `src/conferir_exp3.py`. Checkpoints: `runs/fase2/1_treino_{redonda,comprida}/params_15000`.

## Experimento 4: segunda câmera a 90° (26/12). Critério atingido

Um treino (`pi05-duas`, semente 42, 15.000 passos), 10 objetos, 5 ângulos, 7.200 execuções; todos os ângulos válidos. Comparação pareada com os dois modelos de uma câmera (`varias`).

| 2 cm acima | s42 | s43 | duas câmeras | duas − s42 | duas − s43 |
|---|---|---|---|---|---|
| `g`, linha de visão | 0,34 | 0,35 | 0,13 [0,04; 0,20] | −0,21 [−0,29; −0,13] | −0,23 [−0,30; −0,16] |
| `f` projetada | 0,24 | 0,24 | 0,39 [0,31; 0,47] | +0,15 [0,10; 0,21] | +0,15 [0,08; 0,25] |
| giro comum | 0,58 | 0,58 | 0,20 [0,06; 0,34] | | |
| desvio na linha de visão (cm) | 1,33 | 1,28 | 1,06 | −0,27 | −0,22 |
| desvio de lado (cm) | 0,74 | 0,69 | 0,67 | −0,07 | −0,02 |
| pega em 0° / −30° / +30° | 84/75/65% | 80/74/64% | 89/88/78% | | |

- **No fechamento:** `g` 0,11 [0,02; 0,19], diferenças −0,24 e −0,24, as duas excluem 0. Giro comum 0,14 [−0,06; 0,30].
- **Por objeto:** `g` cai nos 10 objetos, contra as duas sementes.
- **Leitura:** a segunda câmera reduz o erro na linha de visão, em forma e em cm. A parte fixa não diminui; em proporção, aumenta.
- **Limites:** um só treino com duas câmeras. A segunda imagem traz informação de todo tipo, não só profundidade. Os desvios em cm são descritivos (`runs/analises/exp4_descritivo.py`); o critério usou só `g`.
- **Olhada parcial (registro):** Visto em 26/12, 12h30, a pedido do Marcos, antes do fim. O critério e a análise não mudam, e o experimento segue até os 10 objetos. Objetos: butter, milk, salad dressing, ketchup, bbq sauce. 2 cm acima do fechamento: `g` 0,14 com duas câmeras, contra 0,38 (s42) e 0,35 (s43) nos mesmos objetos; diferenças −0,23 e −0,21. Os intervalos deste parcial saem estreitos demais, porque o bootstrap sorteia 10 objetos entre só 5; não citar. Script e saída: `runs/analises/exp4_parcial.py` e `.txt`.

## Experimento 5: SmolVLA (concluído em 27/12, 3h59; 7.200 execuções, todas presentes e todos os ângulos válidos). Critério atingido
- **Treino:** 60.000 passos, lote 32, semente 42, `runs/exp5_smolvla/treino_s42_60000/passo_60000.safetensors`.
- **Porta de entrada: passou.** Válidas de 144 em 0/+30/−30: alphabet soup 126/119/137, butter 144/144/144 (mínimo 100). Pegou: 90/71/88 e 101/93/95.
- **Olhada parcial (registro):** Vista em 26/12, 22h29, a pedido do Marcos, antes do fim. O critério e a análise não mudam, e o experimento segue até os 10 objetos. Objetos: milk (5 ângulos), alphabet soup e butter (só 0 e ±30). 2 cm acima: `g` 0,45 [0,36; 0,52], positivo nos três; nos mesmos objetos e ângulos, 0,39 (s42) e 0,43 (s43). No fechamento: 0,37 [0,26; 0,48]. Com 3 objetos, o intervalo quase não mede a variação entre objetos; não citar. Script e saída: `runs/analises/exp5_parcial.py` e `.txt`.
- **Segunda olhada parcial (registro):** À meia-noite de 26 para 27/12, a pedido do Marcos. Mais salad dressing e ketchup (5 ângulos, todos válidos); 5 objetos. 2 cm acima: `g` 0,39 [0,23; 0,53], positivo nos cinco (salad dressing é o menor, 0,20 [0,05; 0,37]); mesmos objetos e ângulos, 0,36 (s42) e 0,36 (s43). No fechamento: 0,39 [0,19; 0,60]; salad dressing 0,21 [0,00; 0,39]. Não citar. `runs/analises/exp5_parcial2.py` e `.txt`.

| Medida | SmolVLA | s42 | s43 |
|---|---|---|---|
| `g` na linha de visão, 2 cm acima (principal) | **0,36 [0,27; 0,44]** | 0,34 [0,27; 0,40] | 0,35 [0,28; 0,42] |
| `g` de lado | −0,01 [−0,08; 0,07] | 0,00 | −0,04 |
| `f` projetada | 0,24 [0,13; 0,34] | 0,24 | 0,24 |
| Giro comum, 2 cm acima | 0,62 [0,44; 0,74] | 0,58 | 0,58 |
| `g` no fechamento | 0,32 [0,21; 0,45] | 0,35 | 0,35 |
| `f` projetada no fechamento | 0,13 [0,00; 0,25] | 0,24 | 0,27 |
| Giro comum no fechamento | 0,64 [0,38; 0,88] | 0,60 | 0,52 |

- **Critério:** `g` exclui 0 para cima. O efeito existe em um segundo VLA.
- **Por objeto, 2 cm acima:** positivo nos dez; exclui 0 em nove. Exceção: tomato sauce, 0,12 [−0,03; 0,22]. No fechamento, também positivo nos dez, mas inclui 0 em salad dressing, bbq sauce e orange juice.
- **No fechamento a parte fixa é menor** que no π0.5 (−0,12 [−0,22; −0,02] e −0,15 [−0,27; −0,01]); 2 cm acima é igual.
- **Pega** (0/−30/−15/15/30): 0,61/0,62/0,63/0,58/0,53. Desvio na linha de visão e de lado: 1,16 e 0,61 cm.
- **Limites:** um só treino; mesmos dados, vistas e simulador do π0.5. Em orange juice a +15°, 94 episódios têm a medida 2 cm acima (o mínimo de 100 vale para fechamentos, 142).
- Saídas: `runs/analises/exp5/`.

## Experimento 6: sala de estar (concluído em 27/12, 12h49; 3.600 execuções, todas presentes e todos os ângulos válidos). Critério atingido, efeito mais fraco e ausente no fechamento
- **Treino:** 15.000 passos, lote 32, semente 42, `runs/fase2/1_treino_sala/params_15000`.
- **Olhada parcial (registro):** Vista em 27/12, 12h29, a pedido do Marcos, com 4 dos 5 objetos (falta tomato sauce). Critério e análise não mudam. 2 cm acima: `g` 0,15 [0,03; 0,29], positivo nos quatro (butter só 0,03); nos mesmos objetos da cena original, 0,36 e 0,40. **No fechamento o efeito não aparece:** `g` −0,01 [−0,21; 0,16], com milk −0,30; giro comum −0,06 [−0,40; 0,16]. Não citar. Saídas: `runs/analises/exp6/parcial*.txt`.

| Medida (5 objetos) | Sala | Original s42 | Original s43 |
|---|---|---|---|
| `g` na linha de visão, 2 cm acima (principal) | **0,17 [0,04; 0,29]** | 0,36 [0,24; 0,45] | 0,40 [0,30; 0,49] |
| `g` de lado | 0,01 [−0,10; 0,13] | −0,02 | −0,04 |
| Giro comum, 2 cm acima | 0,26 [−0,06; 0,60] | 0,60 | 0,70 |
| `g` no fechamento | **0,07 [−0,14; 0,26]** | 0,36 | 0,36 |
| Giro comum no fechamento | 0,06 [−0,26; 0,30] | 0,54 | 0,50 |
| Desvio na linha / de lado (cm) | 1,04 / 0,67 | 1,34 / 0,75 | 1,23 / 0,68 |
| Erro médio (cm) | 3,9 | 2,3 | 2,1 |

- **Critério:** `g` exclui 0 e é positivo em 5 de 5: atingido. Leitura honesta: o efeito aparece em outra cena com cerca de metade da força, antes do contato, e não é demonstrado no fechamento.
- **Por objeto** (IC em posições e poses): sopa 0,17 [−0,01; 0,36], butter 0,03 [−0,07; 0,13], milk 0,11 [−0,09; 0,31], orange juice 0,29 [0,13; 0,48], tomato sauce 0,12 [−0,10; 0,31]. Só orange juice exclui 0 sozinho.
- **Diferença para a cena original:** −0,19 [−0,35; 0,00] (s42) e −0,23 [−0,39; −0,04] (s43); no fechamento, −0,29 nas duas, excluindo 0.
- **Secundário (`f` muda?):** não demonstrado; nenhum componente exclui 0 (97,5%).
- **Pega** (0/−30/−15/15/30): 0,69/0,71/0,70/0,69/0,58.
- **Limites:** um treino; 5 objetos, com intervalos provavelmente estreitos demais; mesa, fundo, câmera e posições mudaram juntos, então a causa da queda não é conhecida. Milk a +30° tem 99 medidas.
- Saídas: `runs/analises/exp6/`.

## Experimento 7: vistas de treino em +30° (concluído em 27/12, 23h50; 7.200 execuções, todas presentes e todos os ângulos válidos). Parte fixa presa ao mundo
- **Treino:** 15.000 passos, lote 32, semente 42, vistas em `dados/centro30`.
- **Olhada parcial (registro):** Vista em 27/12, 22h38, a pedido do Marcos, com 7 dos 10 objetos (faltam chocolate pudding, cream cheese e tomato sauce). Critério e análise não mudam. Giro do eixo de `f`, 2 cm acima: −3,2° [−11,8; 1,9] contra s42 e 5,1° [−2,5; 11,4] contra s43, as duas na faixa "preso ao mundo"; no fechamento, −0,5° e 3,6°, mesma faixa. `g` 0,21 [0,15; 0,27], contra 0,35 e 0,34. Não citar. Saídas: `runs/analises/exp7/parcial*.txt`.

| Medida | contra s42 | contra s43 | Classe |
|---|---|---|---|
| **Giro do eixo de `f`, 2 cm acima (principal)** | −2,6° [−10,0; 3,3] | 6,1° [−1,1; 13,6] | **presa ao mundo** |
| Giro do eixo de `f`, no fechamento | 6,7° [−3,5; 21,1] | 10,3° [0,5; 27,2] | inconclusivo |

| 2 cm acima | Vistas em +30° | s42 | s43 |
|---|---|---|---|
| `g` na linha de visão | 0,22 [0,16; 0,28] | 0,34 | 0,35 |
| `g` de lado | 0,01 [−0,04; 0,06] | 0,00 | −0,04 |
| `f` projetada | 0,36 [0,25; 0,46] | 0,24 | 0,24 |
| Desvio na linha / de lado (cm) | 1,22 / 0,78 | 1,33 / 0,74 | 1,28 / 0,69 |

- **Critério (principal): atingido, presa ao mundo.** O eixo de `f` fica em 17°; a câmera original está em 10° e o novo centro de treino em 40°. No fechamento a mesma regra dá inconclusivo, mas os dois intervalos excluem 30°.
- **`g` se repete em mais um treino**, positivo nos dez objetos, porém menor: −0,11 [−0,17; −0,04] e −0,13 [−0,20; −0,05]. No fechamento, 0,25 [0,18; 0,31].
- **Pega** em 0/15/30/45/60: 0,76/0,69/0,68/0,63/0,51.
- **Exploratório, depois dos dados (`runs/analises/exp7/forca.py`):** a mancha é mais alongada em 0° (0,62) e perde força até 60° (0,40), diferença 0,22 [0,15; 0,29]; não tem pico em +30°. Modelos ajustados só em s42 e s43 preveem este treino: duas partes, erro 0,13 e 0,11; gira e perde força a partir de 0° no mundo, 0,13 e 0,10 (empate); a mesma com a força centrada na vista de treino, 0,19 e 0,15, pior que duas partes nas duas (os intervalos excluem 0). Ou seja, a alternativa só sobrevive se também tiver uma referência fixa no mundo.
- **Limites:** um treino; não diz o que no mundo prende `f` (cena, robô ou demos).
- Saídas: `runs/analises/exp7/`.

## Experimento 8: duas câmeras, semente 43 (concluído em 28/12, 16h42; 7.200 execuções, todos os ângulos válidos). Critério atingido

Mesma receita do experimento 4, outra semente. Critério fixado antes de treinar (commit `0a8029d`): `g` menor que em A e em B, com as duas diferenças excluindo 0. Checkpoint `runs/fase2/1_treino_duas_s43/params_15000`; saídas em `runs/exp8_duas_s43/` e `runs/analises/volta2/`.

| Medida (2 cm acima, salvo indicação) | Duas câmeras, s42 (exp. 4) | Duas câmeras, s43 (exp. 8) |
|---|---|---|
| `g` na linha de visão | 0,13 [0,04; 0,20] | **0,13 [0,05; 0,21]** |
| menos A | −0,21 [−0,29; −0,13] | **−0,21 [−0,28; −0,13]** |
| menos B | −0,23 [−0,30; −0,16] | **−0,22 [−0,29; −0,16]** |
| menos treino em +30° | −0,10 [−0,20; −0,01] | −0,09 [−0,20; −0,01] |
| `g` de lado | 0,02 | 0,00 |
| parte fixa projetada | 0,39 | 0,37 |
| `g` no fechamento | 0,11 [0,02; 0,19] | 0,13 [0,04; 0,20] |
| `g` sem a pose inicial | 0,10 [0,02; 0,17] | 0,10 [0,03; 0,17] |
| parte da câmera / fixa, cm² | 0,27 / 0,70 | 0,28 / 0,69 |
| desvio na linha / de lado, cm | 1,06 / 0,67 | 1,07 / 0,68 |
| pega em +30° | 78% | 77% |

- Média dos dois treinos: 0,13 [0,05; 0,20]; contra a média de A e B, −0,22 [−0,28; −0,16].
- Contra o treino em +30°, em cm², a diferença do s43 encosta em 0: −0,20 [−0,45; 0,00].
- Por objeto, o padrão se repete: cerca de 0,2 a 0,3 em lata, butter, ketchup, milk e pudim; perto de 0 nos outros cinco (exploratório).
- **Limite:** dois treinos ainda estimam mal a variação entre treinos.

## Conferência das críticas de uma revisão simulada (26/12, exploratório, feito depois de ver os dados)

Um subagente revisou o artigo sem ver o resto do projeto: nota 5 de 10, rejeição fraca enquanto faltarem os experimentos 5 e 6. Conferido com `src/revisor.py`; saídas em `runs/analises/revisor/`.

- **Parte fixa: a crítica procede.** Ela fica a 9° (s42) e 0° (s43) da linha de visão da câmera original, que é o centro das vistas de treino: 0,23 [0,16; 0,31] e 0,25 [0,17; 0,32] ao longo dela. Não acompanha o alcance do robô (27 a 37° fora) nem a linha mão-objeto. Pode ser um hábito preso à vista de treino, e não à mesa. Os dados atuais não separam as duas coisas.
- **±45°: a crítica procede.** Um giro único que também perde força com o ângulo prevê tão bem quanto duas partes: 0,17 contra 0,13 (s42) e 0,20 contra 0,22 (s43); as diferenças incluem 0. O experimento 1 rejeita o giro de força constante, na s42, mas não prova as duas partes.
- **Seleção de episódios: não muda nada.** 89 a 98% válidos por vista em s42 e s43. Só com os válidos em todas as vistas, `g` vai de 0,34 para 0,36 e de 0,35 para 0,37; com duas câmeras fica em 0,13.
- **Duas câmeras em cm²:** parte da câmera 0,88 e 0,83 para 0,27; parte fixa 0,68 e 0,60 para 0,70. A alta de `f` na medida normalizada é efeito da normalização.
- **Não medido:** quanto o braço encobre o objeto em cada vista.

## Segunda revisão simulada (27/12, já com o SmolVLA): 6 de 10, aceite fraco

Revisor novo, sem saber da nota anterior (5). Solidez 3/4, apresentação 3/4, contribuição 2/4, confiança 4/5. Nenhum número errado no rascunho. Conferido na fonte e corrigido no texto:

- **Medimos só a variação, não o erro médio.** O erro médio, 2 cm acima, vai de 1,3 a 2,1 cm em A e B e de 1,6 a 2,2 no SmolVLA; muda só 0,2 a 0,7 cm em relação a 0°, ou seja, é quase fixo na mesa. Parte pode ser o ponto normal de pega. Saída: `runs/analises/revisor2/media.txt` (exploratório).
- Resumo e introdução dizem agora "compatível com duas partes" e citam a alternativa do giro que perde força.
- Entraram no texto ou no apêndice: confirmação antiga que falhou, centro da mancha que anda com a mão (4,5 cm por 10), dados ausentes do modelo de uma vista, exceções do SmolVLA no fechamento, olhadas parciais.
- Figura 1b com intervalos de 95% por objeto.
- **Em aberto:** um treino por intervenção; câmera de punho; se a parte fixa é da mesa ou da vista de treino (experimento 7).
