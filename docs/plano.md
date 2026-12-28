# Plano dos experimentos

Aprovado pelo Marcos em 22/12/2026. Substitui a ordem dos passos de `referencia/01_tese_e_proximos_passos.md`; geometria, métricas e cuidados de lá continuam valendo.

## Tese em vigor (mudada em 23/12, a pedido do Marcos)

**De onde vem a direção do erro em VLAs?** Muda-se uma coisa por vez (câmera, início da mão, vistas do treino) e vê-se se a mancha acompanha. A tese anterior, "o erro gira com a câmera", não se sustentou como regra: com o π0.5 `varias`, 2 de 4 objetos giraram, 1 ficou impreciso e 1 não girou.

## Estado atual

- **Fase 1, passo 1: aprovado (23/12).** Avaliador oficial do OpenVLA: 10 de 10 na alphabet soup (as outras 9 tasks não foram rodadas até o fim). Controlador: 36 de 36 pegas, erro de 1,2 mm. Análise recupera ângulos sintéticos.
- **Fase 1 enxuta: concluída (23/12).** Números em `resultados/fase1.md`. OpenVLA: mancha alongada (2,1), parte do treino 0,49, no limite do critério de 0,50. Com câmera girada ele quase não pega, então não serve para o giro. OFT-Plus: alongada, mas não gira (coeficiente −0,08 [−0,39; 0,35]); inconclusivo por causa do punho.
- **Fase 2, modelo `varias`: concluído (23/12).** Inclinação 0,98 [0,35; 1,64]: gira com a câmera. Com a posição atual do alvo, 0,61 [0,40; 0,84]: parcial. Ver `resultados/fase2.md`.
- **Fase 2, modelo `uma`: concluído (23/12).** Inclinação 0,17 [−0,26; 0,73]: não gira. Parte do treino 0,59 em 0°. A diferença para o `varias` nos ângulos comuns não é significativa. **Fase 2 completa.**
- **Robustez, partes 1 e 2: concluídas (23/12).** Butter gira (0,98 [0,64; 1,29]); tomato sauce impreciso; cream cheese não gira. A mancha não segue a linha mão-objeto. Confirmação forte não atingida. Ver `resultados/robustez.md`. Parte 3 (semente 43): interrompida no começo e adiada para depois dos 10 objetos (23/12, decisão do Marcos); recomeça do zero, com as mesmas definições.
- **Experimento de origem (10 objetos): concluído (23/12).** Pela medida principal, sem efeito de lugar (p = 0,43) e média 0,23 [−0,28; 0,69]. Contra a posição do alvo no fechamento, giro parcial de cerca de 0,6 em 8 de 10. Ver `resultados/origem.md`.
- **Confirmação com a semente 43 nos 10 objetos: concluída (24/12). Critério atingido:** giro comum 0,52 [0,33; 0,65], exclui 0 e 1, ou seja, parcial. A confirmação forte antiga (lata e tomato sauce, posição inicial) falhou. Ver `resultados/resumo_final.md`. **Nada rodando.**
- **Análises sem GPU: concluídas (24/12).** A parte do erro que segue a câmera aponta para a linha de visão e já existe antes do contato; a origem da parte fixa segue em aberto. Exploratório, em `resultados/partes.md`. **Proposta de próximos experimentos em `docs/proximos_experimentos.md`, aprovada pelo Marcos em 24/12; experimentos 1 e 2 rodando.**
- **Experimento 1 (±45°): concluído (24/12).** Duas partes (fixa + câmera) preveem melhor que giro único nos dois treinos; no treino 43 a vantagem ainda inclui 0. Ver `resultados/experimentos.md`. 3 e 4 na fila.
- **Experimento 2 (uma vista): concluído (25/12).** Critério atingido: o efeito não depende de treinar com várias vistas. Mas a parte da câmera fica uns 24° fora da linha de visão, num modelo que quase não pega com a câmera girada.
- **Experimento 3 (demos): concluído (25/12). Não demonstrado:** parte fixa menor sem direção nas demos, −0,09 [−0,17; 0,02], mas o intervalo inclui 0. A parte da câmera se repetiu nos dois treinos novos. Experimento 4 rodando.
- **Experimento 5 (SmolVLA): aprovado em 25/12, na fila depois do 4** (`src/exp5_cadeia.sh`, critérios em `docs/proximos_experimentos.md`). Treino e servidor testados na CPU; memória e velocidade na GPU ainda não.
- **Experimento 4 (duas câmeras): concluído (26/12). Critério atingido:** `g` cai de 0,34 e 0,35 para 0,13; as diferenças excluem 0 contra as duas sementes. A parte fixa não diminui. Um só treino. Ver `resultados/experimentos.md`.
- **Experimento 5 (SmolVLA): concluído (27/12). Critério atingido:** `g` 0,36 [0,27; 0,44], igual ao π0.5 (0,34 e 0,35); positivo nos dez objetos. Um só treino. Ver `resultados/experimentos.md`. Experimento 6 rodando.
- **Experimento 6 (sala de estar): concluído (27/12). Critério atingido por pouco:** `g` 0,17 [0,04; 0,29], positivo em 5 de 5, cerca de metade da cena original. No fechamento não é demonstrado (0,07 [−0,14; 0,26]). Um treino. Ver `resultados/experimentos.md`. Experimento 7 rodando.
- **Experimento 7 (vistas de treino em +30°): concluído (27/12). Critério atingido: parte fixa presa ao mundo** (giro de −2,6° e 6,1°, não 30°); no fechamento, inconclusivo. Um treino. Ver `resultados/experimentos.md`. Volta 1 do loop: notas 7, 7 e 7 (`docs/loop.md`).
- **Experimento 8 (duas câmeras, semente 43): concluído (28/12, 16h42). Critério atingido: a redução se repetiu.** `g` 0,13 [0,05; 0,21], igual ao primeiro treino; −0,21 e −0,22 contra A e B. Ver `resultados/experimentos.md`. GPU com o Marcos até ele liberar.
- **Volta 2 do loop: concluída (28/12).** Notas 7, 7 e 7; mediana 7. A afirmação sobre falhas na linha de visão foi corrigida. Próximo: experimento 9 (câmera de punho), definido e não iniciado. Ver `docs/loop.md`.
- **Revisão simulada (26/12): 5 de 10.** Conferida em `resultados/experimentos.md`. A parte fixa está alinhada com a câmera original do treino, e ±45° não separa duas partes de um giro que perde força. Rascunho corrigido.
- **Segunda revisão simulada (27/12, com o SmolVLA): 6 de 10, aceite fraco.** Rascunho corrigido; ver `resultados/experimentos.md`.
- **Loop autônomo: aprovado em 27/12.** Regras no `CLAUDE.md`, estado em `docs/loop.md`. A volta 1 começa depois do experimento 7; nenhum experimento novo antes dela.
- **Rascunho do artigo:** `paper/main.tex`, compila; organizado pela tese e por três RQs desde 26/12 (a câmera guia o erro? que estrutura explica? o que muda cada parte?); em vermelho o que depende dos experimentos 5 e 6. O texto final é do Marcos.
- **Autorização (22/12/2026):** o Marcos liberou as Fases 1, 1B e 2 de forma autônoma, incluindo o treino nesta máquina. As decisões abaixo seguem os critérios escritos, sem parada em 29/12. Continuam exigindo consulta: publicar (inclui push), apagar resultados e gastar dinheiro.

- **Ordem (confirmada pelo Marcos):** Fase 1 enxuta (passos 1 a 4), depois Fase 2, seja qual for o sinal da Fase 1; a 1B fica para o fim, com o tempo que sobrar.

## Fase 1: teste rápido (até 29/12), sem treinar nada

Alphabet soup. Cada condição tem 9 posições × 16 poses iniciais da mão = 144 execuções, com as mesmas posições e poses em todos os ângulos.

| Passo | O que roda | Execuções | Pergunta |
|---|---|---|---|
| 1. Preparar | Avaliador oficial, controlador roteirizado, análise com dados sintéticos | 20 de teste do OpenVLA, fora o avaliador e o controlador | A medição é confiável? Quanto tempo leva cada execução? |
| 2. Direção | OpenVLA, câmera original | 144 | O erro tem direção? |
| 3. Triagem | OpenVLA em +15° e +30° | 40 (20 por ângulo) | Ele ainda fecha a garra perto do alvo? |
| 4. Giro | OpenVLA-OFT-Plus em 0° e +30° | 288 | A mancha gira com a câmera? |

**Por que as poses ficam em círculo:** o OpenVLA é determinístico, então a variação dentro de cada posição vem da pose inicial. Metade à esquerda e metade à direita poderia alongar a mancha sozinha. A análise também mede quanto do erro a pose inicial explica.

**O passo 2 só começa se** o sucesso ficar perto da referência, o erro do controlador for bem menor que o do VLA e a análise recuperar o ângulo sintético.

**Se a triagem do passo 3 funcionar,** propor ao Marcos o giro completo com o OpenVLA, que não usa câmera de punho.

### Critérios de decisão

- **Alongada:** alongamento acima de 1,5 e intervalo de 95% acima do esperado para um erro redondo com o mesmo n.
- **Coeficiente de giro:** mudança do ângulo da mancha dividida pela mudança do ângulo da câmera.

| Resultado | Decisão |
|---|---|
| Alongada e gira: o intervalo do coeficiente exclui 0 e inclui 1 | Tem potencial: ir para a Fase 2 |
| Alongada, mas não gira | Inconclusivo: a câmera de punho pode esconder o efeito. Marcos decide se treina o π0.5 sem punho |
| Metade ou mais do erro aponta para o ponto do treino | Mudar o foco para a proporção entre treino e câmera |
| Redonda nos dois modelos | Repetir com tomato sauce; se continuar redonda, parar ou rever a tese |

### Definições fixadas em 22/12, antes de qualquer dado

- **Grade:** 3 × 3 posições, a −5, 0 e +5 cm do centro do treino em cada eixo. Se a garra quase nunca fechar, reduzir para ±2,5 cm.
- **Cena:** os outros objetos ficam no estado inicial 0 do LIBERO em todas as execuções; só mudam alvo, mão e câmera.
- **Giro da câmera:** órbita rígida da câmera original em torno da vertical do centro do treino. Assim 0° é a própria câmera original, e o centro fica no mesmo ponto da imagem em todo ângulo. Troca a mira forçada no alvo do documento original, sem misturar giro com mudança de mira.
- **Poses iniciais:** 16 por posição, em dois círculos de 0,8 e 1,6 cm no plano horizontal (8 cada, igualmente espaçadas). Eram 2 e 4 cm; reduzidos em 23/12, antes do passo 2, porque nas demos a mão inicial varia só 0,8 a 1,1 cm (desvio-padrão) e 2 cm fora do padrão já levavam o OpenVLA a errar 8 cm, com altura e orientação padrão. A covariância das poses é redonda por construção.
- **Erro:** mão no primeiro fechamento − centro do alvo no início do episódio, no plano da mesa. Análise de sensibilidade: usar o alvo no instante do fechamento.
- **Primeiro fechamento (corrigido em 23/12, após 3 execuções de teste e antes do passo 2):** início do primeiro trecho com pelo menos 5 comandos seguidos de fechar. O OpenVLA dá "piscadas" de 1 ou 2 passos no comando, sem a garra fechar, e a definição original as contaria como pega. A definição original é reportada como sensibilidade.
- **Referência das demonstrações:** nas demos da alphabet soup, a mancha já é comprida (alongamento 3,2, eixo em 9°, perto da câmera, em 13°). Um modelo que só imita herda isso. Direção no passo 2 não basta como sinal; só o giro separa as hipóteses.
- **Fim da execução:** 40 passos depois do fechamento sustentado, ou 280 passos. O contexto passa a ser "pegou" (alvo subiu mais de 3 cm), não o sucesso da task inteira.
- **Fechamento válido para a mancha:** a até 15 cm do alvo. Os mais distantes e os ausentes são contados à parte.
- **Parte do erro que aponta para o treino:** ajusta-se `erro = −g·d`, com `d` = posição do alvo − centro do treino. A parte é a soma de quadrados explicada por esse termo dividida pela soma de quadrados total do erro (sem tirar a média).
- **Efeito da pose inicial:** regressão linear do desvio na pose inicial; reportar R² e refazer o eixo com o resíduo.
- **Giro parcial (intervalo exclui 0 e 1):** conta como sinal de câmera e segue para a Fase 2, descrito como parcial.
- **Impreciso (intervalo inclui 0 e 1):** não decide nada; é preciso mais execuções.
- **Bootstrap:** 10.000 reamostragens de posições e, dentro delas, de poses; as mesmas em todos os ângulos (pareado). A cobertura é conferida nos dados sintéticos.

## Fase 1B: confirmação sem treino

- Mais ângulos: -30° e ±15°.
- Mais um objeto: tomato sauce, evitando concluir a partir dos ângulos em que os eixos coincidem (-15° e -30°).
- Outro ponto de partida da mão, com a câmera parada, para testar a linha mão-objeto.
- Segundo modelo, de preferência sem punho, se a triagem do passo 3 mostrar que ele funciona com a câmera girada.

## Fase 2: a prova do paper (autorizada; o resultado da Fase 1 define a interpretação)

- Treinar o π0.5 sem punho, com várias câmeras e com uma só.
- Giro completo (E2): 0°, ±15° e ±30°. Referencial após o treino (E4): 0°, ±5° e ±15°.
- **Pendência:** a máquina tem uma RTX 4090 de 24 GB. O treino de referência usa lotes de 192 pares e dificilmente cabe nela. Decisão do Marcos: treinar aqui, com a versão reduzida que couber (LoRA, lotes menores, acúmulo de gradiente). Registrar toda diferença em relação ao treino de referência.

### Definições da Fase 2, fixadas em 23/12 antes de qualquer dado dela

- **Treino:** π0.5 base com LoRA (gemma_2b e gemma_300m), codificador de imagem treinável, só a câmera de cena, sem estado do robô, 10 ações por consulta. Lote 32, 15.000 passos, taxa 5e-5 com cosseno, semente 42. Os dois modelos têm a mesma receita e os mesmos passos; só mudam as vistas.
- **Vistas:** `varias` usa a vista original em 20% das amostras e 4 vistas orbitadas (até ±45°, com pequena variação de eixo, distância e altura) em 80%. `uma` usa só a original.
- **Diferenças em relação ao treino de referência:** LoRA em vez de treino completo, lote 32 em vez de 192 pares, sem termo de consistência entre vistas, só as 10 tasks do LIBERO-Object, sem câmera de punho. O openpi aplica corte de 95%, rotação de até ±5° e variação de cor na imagem, nos dois modelos.
- **Avaliação:** checkpoint final (15.000), nunca o melhor deles; alphabet soup, 144 execuções por ângulo. Executa 5 das 10 ações. A semente do ruído depende da posição e da pose e é igual em todos os ângulos.
- **Ângulo válido:** pelo menos 100 dos 144 fechamentos a até 15 cm do alvo. Ângulo inválido é reportado, mas não entra na inclinação.
- **Medida principal:** inclinação do eixo da mancha em função do ângulo da câmera (mínimos quadrados sobre os ângulos válidos, eixos medidos em relação a 0°), com o mesmo bootstrap pareado. Também reportar o coeficiente de cada ângulo.
- **Critério:** os mesmos da Fase 1 (alongada em 0°; inclinação exclui 0 e inclui 1 = gira; exclui 0 e 1 = parcial; inclui 0 e exclui 1 = não gira; inclui os dois = impreciso). A regra da parte do treino (0,50 ou mais) também vale.
- **`uma`:** mesmas medidas em 0°, ±5° e ±15°; a comparação com `varias` usa 0° e ±15°, comuns aos dois.

## Robustez (1B com o π0.5 `varias`), definida em 23/12 antes de qualquer dado dela

O Marcos autorizou seguir até a ideia ficar robusta, incluindo repetir o treino com outra semente. O resultado da alphabet soup já era conhecido; tudo abaixo é confirmação.

| Parte | O que roda | Pergunta |
|---|---|---|
| 1. Objetos | tomato sauce, butter e cream cheese; 0°, ±15° e ±30°; 144 por ângulo | O giro se repete? |
| 2. Mão | alphabet soup em 0°, mão inicial a ±10 cm em x; 144 por ponto | A mancha segue a linha mão-objeto? |
| 3. Semente | novo treino `varias` com semente 43; alphabet soup e tomato sauce, 5 ângulos | Depende do treino específico? |

- **Medida e critérios:** os da Fase 2, sem mudança. Erro contra a posição inicial do alvo como principal; contra a posição atual como sensibilidade, sempre reportada ao lado.
- **Grade:** ±5 cm para butter. ±2,5 cm para tomato sauce e cream cheese, porque a ±5 cm o tomato sauce encosta na caixa de suco e o cream cheese fica a 5 cm de um vizinho. A parte do treino não é comparável entre grades diferentes.
- **Viabilidade:** antes, o controlador roteirizado faz 36 pegas por objeto, para saber se a grade é fisicamente possível. A altura dele foi ajustada para a alphabet soup, então falha em objeto baixo não invalida o objeto.
- **Mão:** x = inclinação do eixo contra o ângulo real da linha mão-objeto. Linha: inclui 1 e exclui 0. Câmera: inclui 0 e exclui 1. Se um ponto de ±10 cm tiver menos de 100 fechamentos válidos, usam-se os de ±5 cm, que rodam de qualquer forma e são reportados.
- **Confirmação forte:** a inclinação exclui 0 no tomato sauce (previsto desde o plano original) e na alphabet soup com a semente 43. Butter e cream cheese são reportados do mesmo jeito, qualquer que seja o resultado; objeto com mancha redonda ou menos de 3 ângulos válidos conta como "não testável", não como apoio.

## Experimento de origem: por que alguns objetos giram? (definido em 23/12, antes de rodar)

Já conhecidos ao definir: lata e butter giram (grade ±5 cm, lugar A); tomato sauce impreciso e cream cheese não gira (±2,5 cm, lugar B). Lugar, grade e objeto estavam misturados.

- **O que roda:** os 10 objetos do LIBERO-Object com a mesma grade de ±2,5 cm, em 0°, ±15° e ±30°, 144 por ângulo, com o π0.5 `varias` (semente 42). São 8 condições novas; tomato sauce e cream cheese já existem nessa grade. Conferido na CPU: nenhum contato com vizinhos.
- **Lugar A** (−0,12; −0,24): alphabet soup, butter, ketchup, milk, chocolate pudding. **Lugar B** (0,05; −0,10): tomato sauce, cream cheese, salad dressing, bbq sauce, orange juice.
- **Pergunta 1, lugar:** diferença entre as médias das inclinações em A e B, com permutação exata (252 divisões, bilateral). Há efeito de lugar se p < 0,05.
- **Pergunta 2, grade:** lata e butter giram a ±2,5 cm, pelo critério de sempre? Se os dois giram, a grade não explica o padrão. Se nenhum gira, a grade é suspeita.
- **Pergunta 3, geral:** quantos dos 10 giram, não giram, são parciais ou imprecisos, e a média com intervalo.
- **Medida secundária, criada agora:** um giro comum por grupo, ajustado sobre a covariância com ângulo dobrado, em que mancha redonda pesa pouco. Serve porque o eixo de mancha redonda é mal definido. Não substitui a principal.
- **Limites conhecidos:** lugar vem junto com o conjunto de objetos e com os vizinhos da cena. Efeito de lugar aqui não prova que a causa é a posição em si. Como 4 dos 10 objetos motivaram a hipótese, também se reporta a pergunta 1 só com os 6 inéditos (descritivo: o menor p possível é 0,10).

## Confirmação com a semente 43 (definida em 23/12, 21h30, antes de qualquer teste desse modelo)

**Por que muda a medida principal:** no experimento de origem, o erro contra a posição inicial do alvo mistura mira com empurrão (5 a 24% das execuções empurram mais de 0,5 cm em 0°), e várias manchas ficam redondas, sem eixo definido. A troca foi decidida depois de ver os dados da semente 42; por isso **só vale como confirmação nos dados da semente 43**, ainda inexistentes.

- **O que roda:** os 10 objetos, ±2,5 cm, 5 ângulos, 144 por ângulo, com o segundo treino. A alphabet soup a ±5 cm, já prevista, também roda e é reportada.
- **Medida principal:** giro comum aos 10 objetos (ajuste com ângulo dobrado, `src/origem.py`), com o erro contra a posição do alvo **no fechamento**; intervalo por reamostragem de objetos, posições e poses.
- **Previsão, da semente 42:** 0,59 [0,42; 0,74].
- **Critério:** exclui 0 = confirmado que a câmera influencia a direção. Se também excluir 1, o giro é parcial. Se incluir 0, não confirmado.
- **Também se reporta, qualquer que seja o resultado:** a medida antiga (posição inicial), o primeiro comando, só as execuções sem empurrão, e cada objeto separadamente.

## Fase 3: reforço (se der tempo)

- E3 (tamanho do objeto), depois E5 (outros objetos, alturas e sementes). O E5 é o primeiro corte.

## Calendário fixo

Nova busca na literatura em 20/01, envio em 23/01, prazo final em 25/01/2027.
