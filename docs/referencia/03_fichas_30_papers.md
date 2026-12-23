# Fichas dos 30 papers relidos

Notas de leitura feitas por subagentes sobre o texto completo. As citações em inglês foram conferidas por script contra o texto. Confira números no PDF antes de citar.

## 2306.03310 — LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning
- **Autores e data:** Bo Liu et al.; submetido em 5 Jun 2023 (v1), revisado em 14 Oct 2023 (v2)
- **Pergunta/objetivo:** Apresentar o LIBERO, um benchmark de aprendizado contínuo (lifelong learning) para manipulação robótica, e estudar cinco tópicos de LLDM: transferência de tipos de conhecimento, arquitetura de rede, algoritmos de aprendizado contínuo, robustez à ordem das tarefas e uso de pré-treinamento.
- **Simulador:** Robosuite [76], citado como base do pipeline de geração ("Our generation pipeline is built on top of Robosuite [76]"); versão não informada; controlador não informado; resolução das imagens não informada.
- **Benchmarks e suítes:** LIBERO-Spatial, LIBERO-Object, LIBERO-Goal (10 tarefas cada), LIBERO-100 (100 tarefas, dividida em LIBERO-90 com 90 tarefas curtas para pré-treino e LIBERO-Long com 10 tarefas longas para avaliação downstream). Total de 130 tarefas em quatro suítes.
- **Tasks exatas:**
  - LIBERO-Spatial, LIBERO-Object e LIBERO-Goal: o texto não lista as instruções. Descreve apenas o padrão: em LIBERO-Spatial, "all tasks in LIBERO-Spatial request the robot to place a bowl, among the same set of objects, on a plate"; em LIBERO-Object, "All tasks in LIBERO-Object request the robot to pick-place a unique object"; em LIBERO-Goal, "All tasks in LIBERO-Goal share the same objects with fixed spatial relationships but differ only in the task goal". As instruções individuais estão apenas em figuras (Figuras 8 a 10), não no texto.
  - LIBERO-100 (lista nominal): as instruções das 10 tarefas de LIBERO-Long não estão listadas em texto; o paper cita por nome, nas figuras de atenção, apenas "put the white mug on the left plate and put the yellow and white mug on the right plate" (Task 5), "put the yellow and white mug in the microwave and close it" (Task 10) e "put both the alphabet soup and the tomato sauce in the basket" (LIBERO-Long).
  - Exemplo de PDDL (Apêndice C.2): "Open the top drawer of the cabinet and put the bowl in it." (figura 2).
  - Tabela E.3 (Multitask Success Rate), 90 linhas, nomes de ambiente no formato "SCENE + instrução" (rótulos "KITCHEN SCENE1" a "KITCHEN SCENE10", "LIVING ROOM SCENE1" a "LIVING ROOM SCENE6", "STUDY SCENE1" a "STUDY SCENE4"). Contagem: 46 de cozinha, 27 de sala de estar, 17 de estudo. O paper não rotula explicitamente essa tabela como LIBERO-90, mas o número de linhas (90) coincide com LIBERO-90. Instruções (em inglês, como no paper):
    - KITCHEN SCENE1: "open the bottom drawer of the cabinet"; "open the top drawer of the cabinet"; "open the top drawer of the cabinet and put the bowl in it"; "put the black bowl on the plate"; "put the black bowl on top of the cabinet".
    - KITCHEN SCENE2: "open the top drawer of the cabinet"; "put the black bowl at the back on the plate"; "put the black bowl at the front on the plate"; "put the middle black bowl on the plate"; "put the middle black bowl on top of the cabinet"; "stack the black bowl at the front on the black bowl in the middle"; "stack the middle black bowl on the back black bowl".
    - KITCHEN SCENE3: "put the frying pan on the stove"; "put the moka pot on the stove"; "turn on the stove"; "turn on the stove and put the frying pan on it".
    - KITCHEN SCENE4: "close the bottom drawer of the cabinet"; "close the bottom drawer of the cabinet and open the top drawer"; "put the black bowl in the bottom drawer of the cabinet"; "put the black bowl on top of the cabinet"; "put the wine bottle in the bottom drawer of the cabinet"; "put the wine bottle on the wine rack".
    - KITCHEN SCENE5: "close the top drawer of the cabinet"; "put the black bowl in the top drawer of the cabinet"; "put the black bowl on the plate"; "put the black bowl on top of the cabinet"; "put the ketchup in the top drawer of the cabinet".
    - KITCHEN SCENE6: "close the microwave"; "put the yellow and white mug to the front of the white mug".
    - KITCHEN SCENE7: "open the microwave"; "put the white bowl on the plate"; "put the white bowl to the right of the plate".
    - KITCHEN SCENE8: "put the right moka pot on the stove"; "turn off the stove".
    - KITCHEN SCENE9: "put the frying pan on the cabinet shelf"; "put the frying pan on top of the cabinet"; "put the frying pan under the cabinet shelf"; "put the white bowl on top of the cabinet"; "turn on the stove"; "turn on the stove and put the frying pan on it".
    - KITCHEN SCENE10: "close the top drawer of the cabinet"; "close the top drawer of the cabinet and put the black bowl on top of it"; "put the black bowl in the top drawer of the cabinet"; "put the butter at the back in the top drawer of the cabinet and close it"; "put the butter at the front in the top drawer of the cabinet and close it"; "put the chocolate pudding in the top drawer of the cabinet and close it".
    - LIVING ROOM SCENE1: "pick up the alphabet soup and put it in the basket"; "pick up the cream cheese box and put it in the basket"; "pick up the ketchup and put it in the basket"; "pick up the tomato sauce and put it in the basket".
    - LIVING ROOM SCENE2: "pick up the alphabet soup and put it in the basket"; "pick up the butter and put it in the basket"; "pick up the milk and put it in the basket"; "pick up the orange juice and put it in the basket"; "pick up the tomato sauce and put it in the basket".
    - LIVING ROOM SCENE3: "pick up the alphabet soup and put it in the tray"; "pick up the butter and put it in the tray"; "pick up the cream cheese and put it in the tray"; "pick up the ketchup and put it in the tray"; "pick up the tomato sauce and put it in the tray".
    - LIVING ROOM SCENE4: "pick up the black bowl on the left and put it in the tray"; "pick up the chocolate pudding and put it in the tray"; "pick up the salad dressing and put it in the tray"; "stack the left bowl on the right bowl and place them in the tray"; "stack the right bowl on the left bowl and place them in the tray".
    - LIVING ROOM SCENE5: "put the red mug on the left plate"; "put the red mug on the right plate"; "put the white mug on the left plate"; "put the yellow and white mug on the right plate".
    - LIVING ROOM SCENE6: "put the chocolate pudding to the left of the plate"; "put the chocolate pudding to the right of the plate"; "put the red mug on the plate"; "put the white mug on the plate".
    - STUDY SCENE1: "pick up the book and place it in the front compartment of the caddy"; "pick up the book and place it in the left compartment of the caddy"; "pick up the book and place it in the right compartment of the caddy"; "pick up the yellow and white mug and place it to the right of the caddy".
    - STUDY SCENE2: "pick up the book and place it in the back compartment of the caddy"; "pick up the book and place it in the front compartment of the caddy"; "pick up the book and place it in the left compartment of the caddy"; "pick up the book and place it in the right compartment of the caddy".
    - STUDY SCENE3: "pick up the book and place it in the front compartment of the caddy"; "pick up the book and place it in the left compartment of the caddy"; "pick up the book and place it in the right compartment of the caddy"; "pick up the red mug and place it to the right of the caddy"; "pick up the white mug and place it to the right of the caddy".
    - STUDY SCENE4: "pick up the book in the middle and place it on the cabinet shelf"; "pick up the book on the left and place it on top of the shelf"; "pick up the book on the right and place it on the cabinet shelf"; "pick up the book on the right and place it under the cabinet shelf".
- **Objetos:** Spatial: tigelas pretas idênticas (black bowl) e prato (plate); Object e Goal: objetos de cada cena (não listados por suíte). Nos cenários de cozinha, sala e estudo (Tabela E.3, Apêndice C.2): wooden cabinet, kitchen table, stove, microwave, moka pot, frying pan, wine bottle, wine rack, butter, chocolate pudding, ketchup, white bowl, white mug, red mug, yellow and white mug, alphabet soup, cream cheese box, tomato sauce, milk, orange juice, salad dressing, basket, tray, plate, book, caddy, cabinet shelf.
- **Robô real:** não há experimento com robô real; o paper é apenas simulado. Câmeras, tarefas e número de tentativas reais: não informado.
- **Modelos/checkpoints testados:** três arquiteturas de política treinadas do zero: ResNet-RNN, ResNet-T e ViT-T (implementadas pelos autores, sem checkpoint externo). Embeddings de linguagem: BERT (padrão), CLIP, GPT-2 e Task-ID. Pré-treino: "pretrained on the 90 short-horizon tasks" com as mesmas arquiteturas (50 épocas, checkpoint a cada 5 épocas). Câmera de punho: não informado (o texto descreve apenas a observação visual, sem especificar câmeras).
- **Perturbação aplicada:** não há perturbação em relação a um treino de referência. As suítes diferem em distribuição: Spatial varia a localização relativa do bowl; Object varia o tipo do objeto; Goal varia só a meta. Os intervalos de posição inicial são definidos em PDDL, com unidades não informadas (exemplo: bowl com ranges (-0.025 -0.025 0.025 0.025) e yaw 0.0; prato com (-0.025 0.225 0.025 0.275)). Níveis de perturbação em cm ou graus: não informado.
- **Protocolo:** 50 demonstrações por tarefa (teleoperação com 3Dconnexion Spacemouse); 50 épocas de treino por tarefa; avaliação a cada 5 épocas com 20 rollouts de teste, comprimento máximo de 600 passos; melhor checkpoint escolhido; após o treino, avaliação em todas as tarefas anteriores com 20 rollouts cada. Sementes: 100, 200 e 300 (3 sementes). Total: 180 experimentos ("For each combination of algorithm, policy architecture, and task suite, we run the lifelong learning method 3 times ... (180 experiments in total)"). Otimizador Adam, batch 32, taxa cosseno de 0.0001 a 0.00001.
- **Métricas:** Taxa de sucesso (success rate). Seja c(i,j,e) a taxa de sucesso na tarefa j após aprender a tarefa i por e épocas; c(i,i) é o melhor valor entre as épocas avaliadas. FWT_k = (1/11) · soma de c(k,k,e) para e em {0,...,50}. NBT_k = (1/(K−k)) · soma para τ = k+1..K de (c(k,k) − c(τ,k)). AUC_k = (1/(K−k+1)) · (FWT_k + soma para τ = k+1..K de c(τ,k)). Os valores finais são médias sobre k. Menor NBT é melhor; maior FWT e AUC são melhores. Limiares em cm: não informado.
- **Estatística:** média ± erro padrão sobre três sementes; teste t de Student bicaudal, com amostras de tamanhos iguais e variâncias desiguais, p = 0,05, para destacar diferenças significativas (Tabelas 1 e 2). Intervalos de confiança: não informado (usa erro padrão).
- **Resultados principais:**
  1. Tabela 2, LIBERO-Long, SeqL (ResNet-T): FWT 0,54 ± 0,01, NBT 0,63 ± 0,01, AUC 0,15 ± 0,00. ER no mesmo caso: FWT 0,48, NBT 0,32, AUC 0,32.
  2. Tabela 1, LIBERO-Object, ViT-T com ER: FWT 0,70 ± 0,02, NBT 0,28 ± 0,01, AUC 0,57 ± 0,01. Com ResNet-T e ER, AUC 0,44 ± 0,06.
  3. Tabela 3 (LIBERO-Long, ResNet-T, ER): BERT AUC 0,32 ± 0,01; Task-ID AUC 0,33 ± 0,01; o paper relata que não há diferença estatisticamente significativa entre embeddings.
  4. Tabela 2, LIBERO-Goal, PackNet: FWT 0,63 ± 0,02, NBT 0,06 ± 0,01, AUC 0,75 ± 0,01; SeqL no mesmo suíte: AUC 0,22 ± 0,00.
  5. Tabela 8 (MTL, ResNet-T, LIBERO-Long): AUC 0,83 ± 0,00, usado como limite superior.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:** Não mede direção ou forma do erro, câmera, referencial, profundidade ou tamanho do objeto. Sobre memorização/atalhos, há só análise qualitativa de mapas de atenção (sem números): "policies pay more attention to the robot arm and the target placement area than the target object" e "sometimes the policy pays attention to task-irrelevant areas, such as the blank area on the table." O paper conclui que não há correlação positiva "between semantically meaningful attention maps and the policy's performance" (sem coeficiente).
- **O que NÃO faz:** (a) não mede direção/forma do erro de alcance; (b) não gira a câmera para testar se o erro gira; (c) não muda o tamanho do objeto. Também não tem robô real, nem perturbação controlada de posição ou câmera.
- **Limitações declaradas:** A seção 7 "Conclusion and Limitations" não lista limitações explícitas; traz direções futuras (arquitetura para informação espacial/temporal, algoritmos de forward transfer, pré-treino). O checklist marca "Yes" para limitações, sem texto adicional. Atenção é qualitativa; BC é usado em vez de RL.
- **Código/dados:** https://libero-project.github.io (citado no texto como site "for the code and the datasets").
- **Trechos de prova:**
  1. "For benchmarking purpose, we create four task suites (130 tasks in total)"
  2. "The demonstrations are collected by human experts through teleoperation with 3Dconnexion Spacemouse."
  3. "We evaluate the agent’s average success rate over 20 test rollout trajectories of a maximum length of 600 every 5 epochs."
  4. "we run the lifelong learning method 3 times with random seeds {100,200,300}"
  5. "SeqL shows the best FWT over all task suites."
  6. "we observe no statistically significant difference among various language embeddings, including the Task-ID embedding."
  7. "Our generation pipeline is built on top of Robosuite [76], a modular manipulation simulator that offers seamless integration."
  8. "policies pay more attention to the robot arm and the target placement area than the target object."
  9. "First, we observe that ResNet-T and ViT-T work much better than ResNet-RNN on average"
  10. "Results are averaged over three seeds and we report the mean and standard error."

---

## 2406.09246 — OpenVLA: An Open-Source Vision-Language-Action Model
- **Autores e data:** Moo Jin Kim et al. (primeiro autor: Moo Jin Kim); submetido em 13 Jun 2024 (v1), última revisão em 5 Set 2024 (v3)
- **Pergunta/objetivo:** Apresentar um VLA de 7B de código aberto, treinado em 970k demonstrações, e testar se ele generaliza "out of the box" e se pode ser ajustado com eficiência para novos robôs e tarefas.
- **Simulador:** LIBERO (apenas na Seção E, de simulação). Versão: não informado. Controlador: não informado. Resolução: as demonstrações do LIBERO foram regeneradas a 256×256 px (o original era 128×128 px); o modelo usa entrada de 224×224 px.
- **Benchmarks e suítes:** BridgeData V2 WidowX (17 tarefas, 170 rollouts); Google robot (RT-1/RT-2, 12 tarefas, 60 rollouts); Franka-Tabletop (6 tarefas) e Franka-DROID ("Wipe Table"); LIBERO (Spatial, Object, Goal, Long, 4 suítes).
- **Tasks exatas:**
  - *BridgeData V2 WidowX (17, com instruções como no paper):* "Put Eggplant into Pot (Easy Version)"; "Put Eggplant into Pot"; "Put Cup from Counter into Sink"; "Put Eggplant into Pot (w/ Clutter)"; "Put Yellow Corn on Pink Plate"; "Lift Eggplant"; "Put Carrot on Plate (w/ Height Change)"; "Put Carrot on Plate"; "Flip Pot Upright"; "Lift AAA Battery"; "Move Skull into Drying Rack"; "Lift White Tape"; "Take Purple Grapes out of Pot"; "Stack Blue Cup on Pink Cup"; "Put {Eggplant, Red Bottle} into Pot"; "Lift {Cheese, Red Chili Pepper}"; "Put {Blue Cup, Pink Cup} on Plate".
  - *Google robot (12):* "Pick Coke Can"; "Move Apple near Green Can"; "Move Blue Chip Bag near Apple"; "Place Coke Can Upright"; "Open Middle Drawer"; "Move Orange near Brown Chip Bag"; "Pick Pepsi Can"; "Pick Banana"; "Pick Green Cup"; "Place Apple on Plate"; "Place Banana in Pan"; "Move Coke Can near Taylor Swift" (no texto aparece como "Move Coke Can to Taylor Swift").
  - *Franka-Tabletop (6):* "Put Carrot in Bowl (single-instruction)"; "Pour Corn into Pot (single-instruction)"; "Flip Pot Upright (single-instruction)"; "Move <object> onto Plate (multi-instruction)"; "Knock <object> Over (multi-instruction)"; "Cover <object> with Towel (multi-instruction)".
  - *Franka-DROID (1):* "Wipe Table".
  - *LIBERO:* as tarefas de cada suíte não são listadas; o texto descreve as suítes por tipo de variação.
- **Objetos:** Eggplant, pot, pink cup, blue cup, sink, yellow corn, pink plate, carrot, plate, steel pot, skull windup toy, AAA battery, white tape roll, purple grapes, red bottle, cheese, red chili pepper, Coke can, apple, green can, blue chip bag, orange, brown chip bag, Pepsi can, banana, green cup, pan, bowl, red bowl, towel (azul), dustpan, brush. Lista completa por tarefa: parcialmente no Apêndice B.
- **Robô real:** WidowX (BridgeData V2, sink); Google robot (mobile manipulator de RT-1 e RT-2); Franka Emika Panda, em duas configurações: Franka-Tabletop (5 Hz, mesa) e Franka-DROID (15 Hz, mesa móvel). Câmeras: não informado (há menção a câmera estática de terceira pessoa na LIBERO). Tentativas: 10 por tarefa no Bridge (170 no total); 5 por tarefa no Google (60 no total); 10–12 em distribuição e 5–6 fora de distribuição por tarefa no Franka-Tabletop; 18 em distribuição e 12 fora no Wipe Table. Demonstrações de treino: 10 a 150 por tarefa.
- **Modelos/checkpoints testados:**
  - OpenVLA (7B; Prismatic-7B com DINOv2 e SigLIP, base Llama 2), pré-treinado em 970k trajetórias do Open X-Embodiment. Checkpoints no HuggingFace (nomes exatos: não informado).
  - Baselines: RT-1-X (35M), RT-2-X (55B, fechado), Octo (93M), Diffusion Policy (do zero e "matched").
  - Variantes de ablação: OpenVLA (scratch); OpenVLA-Bridge e OpenVLA-Bridge-SigLIP (treinados só no Bridge).
  - Câmera de punho: não usada na LIBERO ("we do not use the wrist camera images"). Nos robôs reais, não informado.
- **Perturbação aplicada:**
  - Generalização fora de distribuição: fundos não vistos (toalha de mesa com céu e nuvens; toalha marrom; toalha branca), objetos não vistos, distratores (objeto vermelho e caixa marrom), posições e orientações não vistas, prato elevado (sem valor em cm), objetos com outro tamanho e forma.
  - Linguagem: instrução nova ("Place Apple on Plate") e objeto alvo trocado no mesmo cenário.
  - Rotação de imagem: as imagens de terceira pessoa da LIBERO são giradas em 180 graus, no treino e no teste.
  - Quantização de inferência: bfloat16, int8 e int4.
  - Não há valores em cm ou graus de deslocamento de objeto.
- **Protocolo:** Avaliação A/B com as mesmas tarefas e estados iniciais entre métodos. LIBERO: 500 tentativas por suíte, média de 3 sementes (1.500 por estatística; 6.000 episódios no total). Demonstrações da LIBERO filtradas por falha (removidas 68, 46, 72 e 121 de 500 nas suítes Spatial, Object, Goal e Long). Limite de passos por episódio: não informado. Sementes: 3 na LIBERO; não informado nos outros conjuntos.
- **Métricas:**
  - Taxa de sucesso (success rate) por tarefa e média, com parcial de 0,5 em algumas tarefas (ex.: "moves towards the correct target object").
  - Franka-DROID: pontuação de 2 pontos por tentativa (2 se varre os três objetos; 1 se varre um ou dois; 0 caso contrário); agregado sobre 60 pontos.
  - Média de ranking entre suítes na LIBERO (1 = melhor).
  - Erro padrão (StdErr) das médias.
- **Estatística:** Média ± erro padrão. Comparação por sobreposição de barras de erro ("both significantly outperform" no Google, que o paper usa sem teste formal). Não há teste de hipótese reportado.
- **Resultados principais:**
  1. Bridge (17 tarefas): OpenVLA 70,6±3,2%; RT-2-X 50,6±3,5%; Octo 20,0±2,6%; RT-1-X 18,5±2,7%.
  2. Google robot (12 tarefas): OpenVLA 85,0±4,6%; RT-2-X 78,3±5,4%; RT-1-X 33,3±6,1%; Octo 26,7±5,8%.
  3. Franka-Tabletop (média): OpenVLA 67,2±4,0%; Diffusion Policy 48,5±4,9%; Octo 43,4±4,7%.
  4. LIBERO (média de SR): OpenVLA 76,5±0,6%; Octo 75,1±0,6%; Diffusion Policy 72,4±0,7%. Em LIBERO-Object, Diffusion Policy fica em 92,5±0,7%, acima do OpenVLA (88,4±0,8%).
  5. Ablação do OpenX: OpenVLA 76,3±4,8% contra OpenVLA-Bridge 45,6±5,6% em 8 tarefas, uma queda de cerca de 30 pontos.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - *Direção do erro:* não medido. A avaliação de linguagem usa parcial de 0,5 se o robô se move na direção do alvo correto.
  - *Câmera:* a rotação de 180 graus das imagens de terceira pessoa na LIBERO é tratada como correção de hardware, não como variável de estudo. No ambiente do Bridge, a posição do robô e da câmera foi reproduzida por aproximação ("rough approximations"), e os autores reconhecem deslocamento de distribuição.
  - *Referencial:* não informado.
  - *Profundidade:* não informado.
  - *Tamanho:* o paper cita "a carrot has a different size and shape" e "the battery is much smaller and thinner", como OOD físico, sem valor controlado.
  - *Memorização:* o paper não testa memorização diretamente. Aponta que o pré-treino no OpenX melhora a generalização (queda de cerca de 30 pontos sem ele).
- **O que NÃO faz:**
  - Medir a direção ou a forma do erro de alcance: não faz.
  - Girar a câmera e ver se o erro gira: não faz. A rotação de 180 graus é uma correção fixa de orientação, não um teste de sensibilidade.
  - Mudar o tamanho do objeto de forma controlada: não faz.
- **Limitações declaradas:** Seção 6: "it currently only supports single-image observations"; o throughput de inferência é baixo para controle de alta frequência (ALOHA a 50 Hz); "it does not yet offer very high reliability on the tested tasks, typically achieving <90% success rate"; questões como tamanho do VLM base e co-treino com dados VL ficaram sem resposta por limitações de cálculo.
- **Código/dados:** https://openvla.github.io (código de treino, notebooks de fine-tuning, checkpoints e dados no HuggingFace).
- **Trechos de prova:**
  1. "by 16.5% in absolute task success rate across 29 tasks and multiple robot embodiments"
  2. "We rotate all third-person images at both train and test time by 180 degrees"
  3. "we do not use the wrist camera images that are additionally provided in the original datasets"
  4. "Average success rates ± StdErr are computed across 170 total rollouts per approach"
  5. "outperforms closed-source model RT-2-X in all categories except for semantic generalization"
  6. "We collect 50 demonstrations of this task for the training dataset"
  7. "Put Carrot in Bowl (single-instruction)"
  8. "it obtains highest average success rate and rank among the tested methods"
  9. "Overall, we find that OpenVLA achieves the highest average performance across both tasks."
  10. "the 30 percent drop in performance observed from ablating OpenX training"

---

## 2504.16054 — π0.5: a Vision-Language-Action Model with Open-World Generalization
- **Autores e data:** Physical Intelligence (primeiro autor listado: Kevin Black, et al.); submetido em 22 Apr 2025
- **Pergunta/objetivo:** Testar se um VLA co-treinado com dados heterogêneos (outros robôs, predição semântica de subtarefas, web, instruções verbais) generaliza para casas totalmente novas em tarefas longas de limpeza e manipulação.
- **Simulador:** Nenhum. Todos os experimentos são em robô real, em casas reais e em cenários mock (casas simuladas fisicamente, não em simulador).
- **Benchmarks e suítes:** Nenhum benchmark público. Avaliação em 4 tarefas com rubrica própria, em "a total of 12 different locations" (o texto cita "three different homes and three different mock kitchens and mock bedrooms respectively"), e experimento de seguimento de linguagem com dois cenários em duas cozinhas não vistas.
- **Tasks exatas:** O paper usa instruções em inglês (ou traduzidas) como nos exemplos do texto, sem lista formal de tarefas de benchmark:
  - Rubrica de quatro tarefas: "Dishes in Sink" (4 pratos, tigelas, tábuas e utensílios para a pia), "Items in Drawer" (colocar o item na gaveta), "Laundry in Basket" (pegar a roupa e colocar na cesta), "Make the Bed" (esticar o lençol e colocar dois travesseiros).
  - Tarefas reais (Fig. 7): "items in drawer", "laundry basket", "dishes in sink".
  - Experimento de linguagem: "put the scissors in the drawer", "put the cutting board into the sink".
  - Exemplo de Fig. 2: "close the cabinets", "put the items in the drawer", "wipe the spill", "put the dishes in the sink"; subtarefas como "pick up the plate", "pick up the cup", "adjust the blanket", "pick up pillow".
  - Limpeza completa de cozinha ou quarto em 10–15 minutos, a partir de um comando de alto nível ("clean the bedroom").
- **Objetos:** Louças (pratos, tigelas, tábuas de corte, utensílios), tesouras, colheres de servir, abridor de latas, mostarda amarela, copo, tigela, prato, colher de plástico, roupas, cesta de roupa, travesseiros, lençol, toalhas. Objetos fora de distribuição: funil, frasco de comprimido, isqueiro de churrasco, isqueiro e óculos de segurança.
- **Robô real:** Dois mobile manipulators, cada um com dois braços de 6 GDL, pinças de dois dedos, base holonômica e elevador de torso (18 ou 19 GDL no total). Câmeras: quatro (frontal, traseira e duas de punho), todas monoculares RGB. Tentativas: 10 avaliações por tarefa e por política; 40 avaliações por política no padrão (4 tarefas × 10). Número de casas reais: 3; quartos e cozinhas mock: não informado, mas o texto fala de 12 locais no total.
- **Modelos/checkpoints testados:**
  - π0.5 (PaliGemma 2B como VLM e um action expert de 300M). Checkpoint: não informado.
  - π0 (baseline).
  - π0-FAST+Flow (baseline, mesmo recipe híbrido de π0.5, mas só com dados de ação, sem HL nem WD).
  - GPT-4 como política de alto nível (baseline zero-shot).
  - Câmera de punho: sim. Os dois punhos e a câmera frontal são usados no inference de baixo nível; as quatro câmeras no de alto nível.
- **Perturbação aplicada:**
  - Não há perturbação controlada em unidades físicas (cm, graus, níveis).
  - Variável principal: número de locais de treino, com 3, 12, 22, 53, 82 e 104 casas.
  - Objetos e cenários fora da categoria de treino (OOD) no seguimento de linguagem.
  - Augmentação de imagem no treino: recorte aleatório de 95%, redimensionamento, rotação de −5° a +5°, e jitter de brilho (0,3), contraste (0,4) e saturação (0,5).
- **Protocolo:** Pré-treino de 280 mil passos (discreto, com tokens FAST) e pós-treino de 80 mil passos (flow matching, α = 10). Avaliação de 10 tentativas por tarefa e política; experimento de locais com 40 mil passos cada, com a mesma quantidade de amostras únicas. Sementes: não informado. Limite de passos por episódio: não informado. Total de rollouts: não informado.
- **Métricas:**
  - Rubrica por tarefa, em porcentagem do total de pontos:
    - Dishes in Sink: +1 por item pego e +1 por item colocado na pia (máx. 8).
    - Items in Drawer: +1 pegar, +1 abrir gaveta, +1 colocar, +1 fechar com o item dentro (máx. 4).
    - Laundry in Basket: +1 pegar, +1 colocar na cesta, +1 roupa inteira dentro (máx. 3).
    - Make the Bed: +1 esticar o lençol, +1 cada travesseiro, +1 lençol bem esticado, +1 cada travesseiro bem posicionado (máx. 5).
  - Taxa de seguimento de linguagem: fração de vezes em que o objeto correto é escolhido.
  - Taxa de sucesso de tarefa: fração de vezes em que o objeto é colocado no lugar certo.
  - Progresso de tarefa (task progress) por ambiente, média de 10 tentativas.
- **Estatística:** Teste t bicaudal, "assuming variable number of trials within the plots", para significância nas figuras. Não há intervalos de confiança numéricos no texto. Com 5 objetos por cena, a taxa de acaso é de cerca de 20%.
- **Resultados principais:**
  1. Casas reais não vistas no treino: π0.5 "was able to consistently succeed on a variety of tasks in each home", mas o texto não dá porcentagens (só a Fig. 7).
  2. Escala de locais: o modelo treinado com 104 locais atinge desempenho "similar" a um controle treinado nas casas de teste. Os números estão só na figura 8.
  3. Ablação do recipe: sem ME e CE, a degradação é "significant" (figura 10); sem WD, a degradação em OOD é "significantly worse" (figura 11). Sem números no texto.
  4. Comparação com VLAs: "π0.5 significantly outperforms both π0 and π0-FAST+Flow" nas casas mock (figura 12). Sem números no texto.
  5. Dados de treino: 400 horas de dados de manipuladores móveis em cerca de 100 casas; 97,6% dos exemplos de treino da primeira fase vêm de outras fontes (outros robôs, web).
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - *Direção do erro:* não medido. A medição é de rubrica (passos completos) e de seguimento de linguagem.
  - *Câmera:* usa quatro câmeras; no treino, rotação de ±5° e recorte de 95% são aplicados como augmentação. Não há teste de rotação de câmera como estímulo de erro.
  - *Referencial:* as ações são alvos de juntas ou de pose do efetuador, com um token `<control_mode>` que indica qual.
  - *Profundidade:* não informado.
  - *Tamanho:* não testado diretamente; há OOD de categoria de objeto (figura 9), sem variar o tamanho.
  - *Memorização / generalização:* a Fig. 8 mostra que a generalização cresce com o número de locais, e que o controle treinado nas casas de teste tem desempenho semelhante ao modelo de 104 locais. Não há teste de memorização separado.
- **O que NÃO faz:**
  - Medir a direção ou a forma do erro de alcance: não faz.
  - Girar a câmera e ver se o erro gira: não faz. Há augmentação de rotação de ±5° no treino, mas sem medir como o erro muda.
  - Mudar o tamanho do objeto: não faz.
- **Limitações declaradas:** Seção VI: "While our VLA exhibits broad generalization, it still makes mistakes." O texto cita: dificuldade com puxadores incomuns e armários difíceis de abrir; observabilidade parcial (o braço oculta um derramamento); o subtarefa de alto nível pode se distrair (ex.: abrir e fechar a gaveta várias vezes); prompts relativamente simples; contexto modesto na memória.
- **Código/dados:** Não informado. O paper cita apenas a página do projeto (https://pi.website/blog/pi05) na afiliação.
- **Trechos de prova:**
  1. "is able to control mobile manipulators in entirely new homes not seen during training"
  2. "The overwhelming majority of training examples provided to π0.5 (97.6% during the first training phase)"
  3. "about 400 hours of data of mobile manipulators performing household tasks in about 100 different home environments"
  4. "training with data from 3, 12, 22, 53, 82, and 104 locations"
  5. "This control attains similar performance as the final 104-location model"
  6. "the other data sources leveraged by our full training recipe are essential for good generalization"
  7. "We use all four cameras for high-level inference, and the wrist and forward cameras for the low-level inference process."
  8. "a two-sided t-test assuming variable number of trials within the plots"
  9. "it still makes mistakes"
  10. "π0.5 significantly outperforms both π0 and our enhanced version"

**Nota de conferência:** o paper usa "12 different locations" no Apêndice A-B, mas o texto não confirma a divisão entre cozinhas e quartos reais e mock. Ficou como "não informado" no campo de robô.

---

## 2508.13103 — Grounding Actions in Camera Space: Observation-Centric Vision-Language-Action Policy
- **Autores e data:** Tianyi Zhang et al. (Zhejiang University; Shanghai AI Lab; SenseTime; Tsinghua; Nanjing University); submetido em 18 de agosto de 2025
- **Pergunta/objetivo:** Melhorar a generalização entre pontos de vista de câmera fazendo a VLA prever a ação do efetuador no frame da câmera (OC-VLA), em vez do frame da base do robô, usando a extrínseca da câmera.
- **Simulador:** ManiSkill2 (SAPIEN); versão não informada. Controlador: política de ação contínua (difusão, DiT, DDPM com 100 passos, DDIM com 10 passos na inferência) e de ação discreta (tokens por bins, decodificação não autorregressiva), ambas sobre a arquitetura Dita. Resolução das imagens: 224×224 (imagem de terceira pessoa, DINOv2).
- **Benchmarks e suítes:** ManiSkill2 (cinco task families selecionadas de um total de 20); dataset próprio gerado a partir dele. Real: tarefas próprias, sem benchmark nomeado.
- **Tasks exatas:** ManiSkill2: PickCube-v0, StackCube-v0, PickSingleYCB-v0, PickClutterYCB-v0, PickSingleEGAD-v0. Instruções em inglês dessas tasks: não informado. Real, Câmera 1 (15 tasks, instruções como no paper): Task 1 "Pick up the carrot into the box."; Task 2 "Open the storage box."; Task 3 "Close the storage box."; Task 4 "Press the blue button." (apêndice: "Press the (blue/red/yellow/green) button."); Task 5 "Pick up the cup into the wood grid."; Task 6 "Prepare the dishes."; Task 7 "Bake the bread."; Task 8 "Push the book into the black square."; Task 9 "Put the marker into the pen container."; Task 10 "Fold the nesting dolls together."; Task 11 "Stack the bowls."; Task 12 "Push the toy car into the black square."; Task 13 "Pour the water from the teapot to the cup."; Task 14 "Fold the towel."; Task 15 "Put the bone into the plate then put the plate into the stove then close the stove." Câmera 2 (8 tasks, rotuladas "Task 1 to Task 8"): mesmos índices acima, sem lista separada. Inconsistência: a legenda da Tabela II chama a Task 6 de "Cook" e a Task 15 de "Use the microwave", enquanto o apêndice usa "Prepare the dishes" e "stove/microwave".
- **Objetos:** Simulação: cubo (PickCube, StackCube), objetos YCB (PickSingleYCB, PickClutterYCB) e objetos EGAD (PickSingleEGAD); nomes específicos não informados. Real: cenoura, caixa de armazenamento, botão azul, copo, pão, livro, marcador, pote de canetas, bonecas (nesting dolls), cubos/tigelas, carrinho de brinquedo, bule, toalha, osso, prato, fogão ou microondas.
- **Robô real:** Franka Emika Panda, 7 GDL, com garra Robotiq 2F-85. Três RealSense D435i RGB-D. Duas câmeras para coleta e avaliação few-shot (Câmera 1 e Câmera 2); uma câmera nova, perto da Câmera 1, só para avaliação zero-shot. Tentativas: 10 por task por condição (Tabela II e Tabela III).
- **Modelos/checkpoints testados:** OC-VLA (Camera Base, o proposto) em duas variantes de ação; Robot Base (mesma arquitetura, ação no frame da base); OpenVLA-OFT e π0 com protocolos oficiais, como baselines. Todos os modelos reais são ajustados a partir de pesos pré-treinados no Droid. Apenas câmera de terceira pessoa: o modelo usa "only a language description and an RGB image from a third-person camera" (apêndice), sem câmera de punho.
- **Perturbação aplicada:** Real: "slight perturbations to the camera position" durante a coleta da Câmera 2 (valores em cm ou graus não informados); câmera nova "mounted near Camera 1" (posição não quantificada); extrínsecos recalibrados na Câmera 2. Simulação: 300.000 pontos de vista amostrados aleatoriamente; 20 por trajetória; ângulos e distâncias dos intervalos: não informado.
- **Protocolo:** Simulação: ~40.000 trajetórias; divisão 19:1 treino/validação (apêndice diz 5% de validação, consistente com 19:1); avaliação em circuito fechado com 100 trajetórias por família, total de 500. Treino do zero: 30.000 passos, batch 2.048 (256 por GPU, 8 A100). Real: 15 tasks (Câmera 1) e 8 tasks (Câmera 2), 10 demonstrações por task (10-shot); 20.000 passos, batch 512; 10 tentativas por task por condição. Sementes: não informado. Limite de passos por episódio: não informado. Total de rollouts: não informado de forma consolidada.
- **Métricas:** Taxa de sucesso (%) por task e média ("Avg") entre as tasks. Critério de sucesso por episódio: não informado.
- **Estatística:** Nenhum intervalo de confiança, teste estatístico ou desvio entre sementes aparece no texto. Não informado.
- **Resultados principais:**
  1. ManiSkill2 (Tabela I), todas as tasks: ação discreta robot base 38,6% → câmera 52,4% (+13,8 pp; "about 14%" no texto); ação contínua 45,2% → 53,2% (+8,0 pp).
  2. ManiSkill2, PickC contínuo: 71,0% → 88,0%; ClutterYCB contínuo: 15,0% → 19,0%.
  3. Real, 10-shot, Câmera 1 fixa (Tabela II): Robot Base 58,0% → Camera Base 68,0% (+10 pp); OpenVLA-OFT 63,3%; π0 50,7%.
  4. Câmera nova (zero-shot, "(var)"): Camera Base cai 14 pp (68,0% → 54,0%); OpenVLA-OFT cai 21,3 pp (63,3% → 42,0%); π0 cai 16,0 pp (50,7% → 34,7%); Robot Base cai 16,7 pp (58,0% → 41,3%).
  5. Perturbações leves de câmera (Tabela III, tasks 1–8): Robot Base 61,3% contra Camera Base 73,8% (+12,5 pp).
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - *Direção do erro:* não medida. O texto diz que a base do robô "produces inaccurate grasp localization" (qualitativo, Fig. 5).
  - *Câmera:* perturbação leve (não quantificada) e câmera nova perto da Câmera 1 (não quantificada). Não há graus nem cm.
  - *Referencial:* o ponto central. A ação é transformada da base para a câmera por A_cam = T A_world T⁻¹ (Eq. 4) e volta na inferência. Resultado: Robot Base vs Camera Base, +13,8 pp em discreto e +8,0 pp em contínuo, e +10 pp no real fixo.
  - *Profundidade:* não medida; o método usa só RGB e extrínseca, sem depth no texto.
  - *Tamanho do objeto:* não testado.
  - *Memorização:* não testada diretamente. O argumento teórico é que, com ação na base, a câmera de cada viewpoint precisa ser inferida (III-C); as ablações de #Obs, #Traj e ViT congelado mantêm a vantagem da câmera (por exemplo, 16,6% → 27,8% com ViT congelado).
- **O que NÃO faz:**
  - Medir direção ou forma do erro de alcance: não faz.
  - Girar a câmera e verificar se o erro gira junto: não faz.
  - Mudar o tamanho do objeto: não faz.
- **Limitações declaradas:** Não há seção de limitações no texto. Limitação explícita: o método "explicitly requires camera extrinsics" (IV-A), o que o torna dependente de calibração. Usa pré-treino no Droid, por ter extrínsecos (IV-A). Os autores dizem que o método "introduces no architectural overhead" (conclusão).
- **Código/dados:** "The code will be publicly available." Sem URL no texto: não informado.
- **Trechos de prova:**
  1. "the models typically predict end-effector poses within the robot base coordinate frame, resulting in spatial inconsistencies"
  2. "Leveraging the camera’s extrinsic calibration matrix, OC-VLA transforms end-effector poses from the robot base coordinate system into the camera coordinate system"
  3. "This improvement is particularly pronounced in models utilizing a discrete action space, where we observe an increase in success rate of about 14%."
  4. "In contrast, our method shows only a 14% decrease, outperforming all baselines in this setting."
  5. "OpenVLA-OFT, which performs as the best baseline under the 10-shot setting, suffers a performance drop of over 20%."
  6. "the model achieves a further 10% improvement in the metric of success rate"
  7. "the results in Table III demonstrate the advantage of using camera-base coordinate actions as prediction targets"
  8. "The model predicts actions in the third-person camera base coordinate, while the baseline model predicts actions in the robot base coordinate."
  9. "explicitly requires camera extrinsics to transform robot-centric actions into the camera frame"

---

## 2509.25390 — SpinBench: Perspective and Rotation as a Lens on Spatial Reasoning in VLMs
- **Autores e data:** Zhang et al. (Yuyou Zhang, primeiro autor; CMU e Mitsubishi Electric Research Labs); submetido em 29 Sep 2025 (v1), revisado em 28 Feb 2026 (v2)
- **Pergunta/objetivo:** Diagnosticar, com um benchmark de categorias finas, onde VLMs falham em raciocínio espacial (translação, rotação, pose relativa e mudança de ponto de vista), com foco em tomada de perspectiva.
- **Simulador:** Infinigen, gerado no Isaac Sim (versão não informada), com renderização de 480×480 px (RTX Path Tracing). Controlador: não se aplica. As imagens reais vêm de ABO, Multi-View Car e Stereo Face Database; o paper não traz resolução específica para elas.
- **Benchmarks e suítes:** SpinBench (próprio, 2.739 amostras e 51 subtipos, segundo o Apêndice A.3; o texto principal diz 2.7k). Fontes: Infinigen (sintético), ABO (objetos reais), Multi-View Car Dataset (Ozuysal et al., 2009) e Stereo Face Database (Fransens et al., 2005). Comparações: CLEVR, BLINK, SpaCE-10, 3DSRBench, SPHERE, ViewSpatial-Bench, MindCube, OmniSpatial.
- **Tasks exatas:** os 51 subtipos estão na Tabela 4 (ex.: infinigen_spatial_relation_grounding_left_right; infinigen_rotation_selection_back_full_occlusion; face_rotation_classification_viewer_perspective; object_mental_rotation). Os templates em inglês citados no texto são: "Which object is on the left?"; "Is A on the left or right of B?"; "Which object is in the back?"; "Is the mug in front of or behind the Rubik's cube?"; "Two of these images show the same object at different views, which one is different?"; "A is to the right of B in the front view" (premissa); "rotate 135 degrees clockwise" (mental rotation); "turn left" (face, referencial do observador). Instrução de saída no fim: "Only answer with a single capital letter from (A, B)." Não há lista completa de todos os 51 templates no texto.
- **Objetos:** Infinigen: 21 itens do YCB (ex.: banana, soup can, mug, Rubik's cube, mustard bottle, marker, foam brick, scissors, bottle, canned food, clamp). ABO: objetos domésticos geometricamente estruturados. Cars: 20 carros. Faces: 100 pessoas, 8 poses. Mental rotation: cadeira, sofá com almofadas.
- **Robô real:** não se aplica. Não há robô nem tentativas de robô.
- **Modelos/checkpoints testados:** 7 proprietários (GPT-5, o4-mini, GPT-4o, GPT-4.1, Gemini 2.5 Pro, Claude 4 Sonnet, Claude 3.5 Haiku); open-source de 1B a 38B: InternVL2.5, InternVL3, InternVL3.5, Qwen2-VL, Qwen2.5-VL, Qwen3-VL, Gemma-3, LLaVA-interleave, LLaVA-OneVision-7B, Molmo-7B, MiniCPM-V-2.6, Phi-3.5-vision; modelos espaciais: SpaceQwen2.5-VL, SpaceOm, SpaceThinker, Cosmos-Reason1 (com variantes CoT). Ajuste fino com GRPO (Apêndice E): Qwen3-VL-4B-Instruct e Qwen3-VL-8B-Instruct, sobre 5.900 amostras em 6 épocas. Câmera de punho: não se aplica. Contagem de modelos inconsistente (ver problemas).
- **Perturbação aplicada:** (i) aumento simétrico (inverter relação e resposta) e sintático (reformular pergunta); (ii) premissa no prompt (com ou sem); (iii) oclusão (nenhuma, parcial, total); (iv) referencial do sujeito ou do observador em faces; (v) CoT contra resposta direta; (vi) entrada com mapa de profundidade do DepthAnything concatenado horizontalmente; (vii) resolução alta, com imagem original em vez de máximo 256 px. Número de imagens por tarefa: 1 a 4 (Tabela 4). Ângulos: ABO com 72 vistas a cada 5°; cars amostrados a cada 45° nas rotações; mental rotation de 45° a 180° (ABO).
- **Protocolo:** temperatura 0.0; top-p 1.0; resposta extraída de tags <answer> ou letra isolada. Humanos: 12 sujeitos (um fez todas as 2.599 perguntas; onze fizeram 200 cada). Sementes: fixadas na amostragem; valor não informado. Limite de passos: não se aplica. Total de rollouts: não informado.
- **Métricas:**
  - Acurácia bruta: proporção de respostas corretas.
  - κ de Cohen: "chance-corrected accuracy", ajustado pela cardinalidade das opções (κ = 0 acaso; 1 perfeito).
  - Consistência pareada: média das taxas de consistência simétrica entre pares de perguntas e suas variantes (ambas corretas ou ambas erradas).
  - Perfect Rate: casos em que as quatro variantes concordam (CCCC ou WWWW), sobre o total de casos de quatro variantes.
  - Correlação de Pearson e de Spearman (entre desempenho de modelos e entre tempo humano e acurácia por subtipo).
- **Estatística:** Pearson r entre acurácia e consistência (r = 0.874 na legenda da Figura 4; r = 0.891 no texto, p < 0.05). Correlação humano-VLM por subtipo: Pearson r = −0.5399 (p < 0.0001), Spearman ρ = −0.5082 (p = 0.0001), n = 51. Correlação com benchmarks externos (Tabela 6) com n = 7 a 12 modelos; p-valores variam entre 0.137 e 0.836. Sem intervalos de confiança para as acurácias.
- **Resultados principais:**
  1. Acurácia e consistência (Tabela 5): gpt-5 78.5% de acurácia e 97.0% de consistência; gemini-2.5-pro 75.2% e 94.4%; Molmo-7B 51.8% de acurácia e 73.5% de consistência.
  2. Viés egocêntrico em rotação de faces (Tabela 3): Gemini 2.5 Pro κ de −0.66 em alocêntrico e 0.94 em egocêntrico; Molmo-7B-D-0924 mesmos valores; InternVL3-38B −0.47 e 0.31; Qwen2.5-VL-32B −0.49 e 0.29.
  3. gpt-5 (Seção B.2): κ = 0.55 (acurácia 0.78) em alocêntrico e κ = 0.63 (0.814) em egocêntrico.
  4. Humanos: acurácia 0.921 ± 0.091, tempo médio 11.6 s; perspective taking é o grupo mais lento, com 19.0 s.
  5. Tomada de perspectiva com premissa: 16 de 39 modelos (41%) ficam abaixo do acaso; sete modelos chegam a mais de 95%.
  6. Ajuste fino (Tabela 9): Qwen3-VL-8B passa de 0.302 para 0.398 de recompensa de validação; 4B passa de 0.344 para 0.389.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - *Direção do erro:* viés para o ponto de vista do observador. Modelos que acertam mais a tarefa egocêntrica erram mais a alocêntrica (Tabela 3). Não é medido como vetor de erro de alcance.
  - *Câmera:* o paper usa múltiplas câmeras com intrínsecos e extrínsecos aleatórios na simulação e órbitas horizontais de câmera na tarefa de tomada de perspectiva. Não compara se o erro gira com a câmera, nem testa rotação da câmera isoladamente.
  - *Referencial:* é a variável central para faces (own perspective contra viewer perspective). O texto diz que os modelos "default to egocentric interpretations".
  - *Profundidade:* Relações near/far e front/behind são testadas com aumento simétrico. O mapa de profundidade do DepthAnything reduziu a acurácia geral na maioria dos modelos (Figura 6, sem números no texto).
  - *Tamanho:* o paper não varia o tamanho de objetos como fator. A escala dos objetos é randomizada na geração do Infinigen (posição, orientação e escala "within bounded 3D ranges"), sem efeito reportado.
  - *Memorização:* não medida. O paper reduz viés de linguagem com múltiplos templates, mas não testa memorização de imagens.
- **O que NÃO faz:**
  - Medir direção ou forma do erro de alcance: não faz. Não há alcance nem robô.
  - Girar a câmera para ver se o erro gira: faz variação de ponto de vista em órbitas horizontais, mas não gira a câmera sobre a mesma cena para comparar erros.
  - Mudar o tamanho do objeto: não faz como variável controlada.
- **Limitações declaradas:** o paper não cobre containment, support nem relações verticais (in, on, above). A análise restringe-se ao plano horizontal ("all tasks are defined in a horizontal 2D plane"). Os resultados de correlação com benchmarks externos são de poucos modelos.
- **Código/dados:** site anônimo https://spinbench25.github.io/ (citado como "anonymous project website"). Código e scripts de geração: "plan to release code and data generation scripts in the near future", ou seja, ainda não disponíveis no texto.
- **Trechos de prova:**
  1. "Results reveal systematic weaknesses: strong egocentric bias, poor rotational understanding, and inconsistencies under symmetrical and syntactic reformulations." (Abstract)
  2. "even when the question explicitly requires an alternate viewpoint" (Seção 4.2, Viés de perspectiva)
  3. "Notably, gpt-5 ranks best on the allocentric task (κ=0.55, 0.78 accuracy) and second-best on the egocentric task (κ=0.63, 0.814 accuracy)." (Seção 4.2)
  4. "this modification consistently led to a decrease in overall accuracy across nearly all evaluated models." (Seção 4.2, The Effect of Different Inputs)
  5. "Cosmos-Reason1-7B benefits most, with an average improvement of +0.221 across tasks and gains in 7 of 9 categories." (Seção 4.2, CoT)
  6. "Its largest boosts occur on perspective-taking tasks, +0.650 and +0.650 on perspective-taking with and without premise (back)" (Seção 4.2) — ver problema abaixo.
  7. "with a significant negative correlation (r=−0.54, p<0.05)" (Seção 4.2)
  8. "Despite nearly 10× more pixels, we observe no systematic accuracy gains." (Seção 4.2)

- **Problemas encontrados na extração:**
  - Número de modelos varia: "43 VLMs" (Resumo, Seção 4 e Figura 3), "37 VLMs" (Conclusão e Apêndice C.3), "39 models" (Seção 4.2, acurácia com premissa), "46 vision-language models" (legendas das Figuras 35 e 36). A lista de Seção 4.1 soma 7 proprietários + 33 open-source = 40, sem contar os modelos de CoT. Não há como reconciliar sem a tabela completa.
  - Número de variantes agrupadas: "23 grouped task variants" (Seção 4.2) e "26 grouped task variants" (legenda da Figura 3 e Figura 32).
  - Correlação acurácia × consistência: r = 0.874 (legenda da Figura 4) e r = 0.891 (texto, Seção 4.2).
  - CoT no Cosmos: o texto diz "+0.650 and +0.650" para perspective-taking com e sem premissa (back). A Tabela 2 dá +0.600 com premissa (back) e +0.650 sem premissa (back).
  - O Resumo diz "scaling analysis shows both smooth improvements and emergent capabilities"; a Seção 4.2 atribui emergência a identity matching com modelos de 7B–8B+ sem tabela de escala explícita para confirmar.

---

## 2510.03827 — LIBERO-PRO: Towards Robust and Fair Evaluation of Vision-Language-Action Models Beyond Memorization
- **Autores e data:** Xueyang Zhou et al.; submetido em 4 Oct 2025 (v1), revisado em 25 May 2026 (v2)
- **Pergunta/objetivo:** Verificar se modelos VLA avaliados no LIBERO dependem de memorização, criando o LIBERO-PRO, um benchmark com perturbações em objetos, posições iniciais, instruções e ambientes.
- **Simulador:** LIBERO (o texto não cita explicitamente Robosuite nem versão); versão não informada; controlador não informado; resolução das imagens não informada.
- **Benchmarks e suítes:** LIBERO (padrão) e LIBERO-PRO (extensão proposta). Menciona "libero-goal" como suíte e diz que o OpenVLA usa quatro checkpoints oficiais "trained on different LIBERO suites" (nomes das suítes não listados no texto).
- **Tasks exatas:** Instruções citadas no texto (em inglês, como no paper):
  - "Pick up salad dressing and place it in basket." (legenda da Figura 2 e 3); no corpo: "Pick up the salad dressing and place it in the basket."
  - "pick up the bowl and place it on the stove" (tarefa 1 da Seção 2.4)
  - "turn on the stove" (tarefa 2 da Seção 2.4)
  - "pick up the bowl, place it on the stove, and then turn on the stove" (tarefa combinada, Seção 2.4)
  - Instruções sem sentido: "fdsgfdsgsd" e "xxx" (Figura 3b)
  - Lista completa das tasks de LIBERO-PRO: não informado no texto (a Tabela 7, citada na Seção 5.2, não está no texto extraído). O paper também não lista as tasks das suítes do LIBERO.
- **Objetos:** salad dressing (bottle), alphabet soup (substituto de objeto), bowl, stove, basket.
- **Robô real:** não há experimento com robô real; a avaliação é em simulação. Câmeras, tarefas reais e número de tentativas reais: não informado.
- **Modelos/checkpoints testados:** OpenVLA (quatro checkpoints oficiais, um por suíte LIBERO), pi0 e pi0.5 (um checkpoint oficial cada). As fontes exatas dos checkpoints (URL ou Hugging Face) não estão no texto: não informado. Citações: OpenVLA [8], pi0 [1], pi0.5 [6]. Câmera de punho: não informado.
- **Perturbação aplicada:**
  - Objeto (k=O): cor, textura e escala ("we modify object color, texture, and scale"). Valores: não informado.
  - Configuração inicial (k=R): mudança de posição do objeto. Na Figura 4, OpenVLA e pi0 colapsam quando o deslocamento "exceeds 0.2 units"; pi0.5 mantém desempenho não trivial "up to roughly 0.4 units". A unidade não é informada (cm ou metros não especificados).
  - Instrução (k=L): paráfrases semânticas e tokens sem sentido.
  - Tarefa (k=T): novos conjuntos de objetos e metas.
  - Ambiente (k=E): fundo e iluminação.
  - Limites δ_k e ε: definidos como parâmetros, mas os valores não aparecem no texto (não informado). Graus: não informado.
- **Protocolo:** 50 episódios por tarefa ("Consistent with the original LIBERO protocol, we set the number of evaluation episodes to 50 per task"). Sementes: não informado. Limite de passos: não informado (o paper usa H na definição, sem valor). Total de rollouts: não informado.
- **Métricas:** Taxa de sucesso. Política avaliada por J(π_θ; T) = P[∃t ∈ {0,…,H}, G(s_t, l) = 1], probabilidade sobre trajetórias sob o ambiente e, com G como predicado binário de sucesso. Restrições de perturbação: dist_k(x, x^(k)) ≤ δ_k e d_TV(T, T^(k)) > ε (distância de variação total). Limiares em cm: não informado.
- **Estatística:** não informado; não há intervalos de confiança, erro padrão nem teste estatístico no texto.
- **Resultados principais:**
  1. Acima de 90% de acurácia no LIBERO padrão, mas "their performance collapses to 0.0% under our generalized setting" (Resumo).
  2. Pi0.5 atinge 0,38 de sucesso na libero-goal com mudança de posição, contra 0 para OpenVLA e pi0 (Seção 5.2).
  3. Com deslocamento do objeto acima de 0,2 unidades, OpenVLA e pi0 caem a zero; pi0.5 cai a zero após cerca de 0,4 unidades (Seção 2.3).
  4. Os números da Tabela 7 (resultados completos por perturbação) não estão no texto extraído: não informado.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - Direção do erro: qualitativo. Com deslocamentos pequenos, "the end-effector to move toward the original, memorized location rather than the object's actual position". Não há medida numérica de direção.
  - Câmera, referencial e profundidade: não são variados nem medidos.
  - Tamanho: a escala do objeto é uma das perturbações (Seção 4.3), mas o texto não traz resultados por escala.
  - Memorização: afirmação qualitativa, sem números; por exemplo, "models persist in executing grasping actions when the target object is replaced with irrelevant items" (Resumo), e saídas que "remain unchanged even when given corrupted instructions" (Resumo).
- **O que NÃO faz:** (a) não mede direção nem forma do erro de alcance de forma quantitativa; (b) não gira a câmera para verificar se o erro gira; (c) não reporta resultados de mudança de tamanho do objeto no texto, embora a escala esteja listada como perturbação. Também não tem robô real.
- **Limitações declaradas:** O texto não tem seção de limitações; a Conclusão (Seção 7) não lista limitações. O checklist não está presente no texto extraído: não informado.
- **Código/dados:** https://github.com/Zxy-MLlab/LIBERO-PRO
- **Trechos de prova:**
  1. "Experimental results reveal that, although existing models achieve over 90% accuracy under the standard LIBERO evaluation"
  2. "models persist in executing grasping actions when the target object is replaced with irrelevant items"
  3. "Consistent with the original LIBERO protocol, we set the number of evaluation episodes to 50 per task."
  4. "for both OpenVLA and pi0, task success collapses once the displacement exceeds 0.2 units"
  5. "Pi0.5 achieves a 0.38 success rate in the libero-goal task under position changes, compared to 0 for OpenVLA and Pi0"
  6. "For fairness, OpenVLA is assessed using four official checkpoints trained on different LIBERO suites"
  7. "Even small offsets lead the end-effector to move toward the original, memorized location rather than the object’s actual position."
  8. "For object variation, we modify object color, texture, and scale."
  9. "Pick up the salad dressing and place it in the basket."
  10. "Our code is available at: https://github.com/Zxy-MLlab/LIBERO-PRO."

---

## 2510.13626 — LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models
- **Autores e data:** Senyu Fei et al.; submetido em 15 Oct 2025 (v1), revisado em 26 Dec 2025 (v3)
- **Pergunta/objetivo:** Verificar a robustez de modelos VLA a perturbações controladas em sete dimensões (layout de objetos, ponto de vista da câmera, estado inicial do robô, instrução de linguagem, luz, textura de fundo e ruído de sensor) e construir o LIBERO-Plus, um benchmark de generalização.
- **Simulador:** LIBERO (o texto cita LIBERO como ferramenta de diagnóstico; Robosuite não é citado diretamente). Usa arquivos BDDL e interface de classe "Problem" para perturbar cena e câmera. Versão não informada; controlador não informado; resolução das imagens não informada.
- **Benchmarks e suítes:** LIBERO, com quatro sub-suítes usadas na geração: Spatial, Object, Goal e Long ("We began with the 40 evaluation tasks from LIBERO"). Benchmark construído: LIBERO-Plus, com 10.030 tarefas em sete dimensões e 21 subdimensões.
- **Tasks exatas:** O paper não lista as 40 tarefas do LIBERO. Exemplos citados no texto (em inglês, como no paper):
  - "pick up the alphabet soup" trocada por "pick up the tomato sauce" (Seção 4.2); no Apêndice E: "pick up the alphabet soup and place it in the basket" e "pick up the tomato sauce and place it in the basket".
  - Apêndice E, casos: tarefa com butter ("the new instruction specified picking up the butter"), tomato sauce, chocolate pudding e cream cheese.
  - Tabela 4 (reescrita de linguagem, categoria Original): "push the plate to the front of the stove"; R1: "before turning on the burner, push the plate to the front of the stove"; R2: "propel the flat surface used for holding food toward the area designated for cooking heat adjustment"; R3: "make sure the plate ends up at the front of the stove".
  - Exemplo de nome de tarefa (A.1, O2): "pick_up_the_black_bowl_next_to_the_cookie_box_and_place_it_on_the_plate".
  - Lista completa das 40 tarefas: não informado.
- **Objetos:** alphabet soup, tomato sauce, butter, chocolate pudding, cream cheese, black bowl, cookie box, plate, stove, basket, burner. O conjunto de distratores tem 416 objetos.
- **Robô real:** não há experimento com robô real; a avaliação é em simulação. Câmeras, tarefas reais e número de tentativas reais: não informado.
- **Modelos/checkpoints testados:** dez modelos (Tabela 6 e Apêndice B), com repositórios:
  - OpenVLA: https://huggingface.co/openvla
  - OpenVLA-OFT: https://huggingface.co/moojink (câmera de punho usada)
  - OpenVLA-OFT_w: variante de OFT só com a câmera de terceira pessoa (sem câmera de punho), "trained from OpenVLA ... on four LIBERO benchmark suites for 150K steps"
  - OpenVLA-OFT_m: versão mix-SFT, "jointly trained across all four LIBERO suites" (a Tabela 6 aponta para o checkpoint "openvla-7b-oft-finetuned-libero-spatial", o que conflita com o texto)
  - NORA: https://huggingface.co/declare-lab
  - WorldVLA: https://huggingface.co/Alibaba-DAMO-Academy/WorldVLA
  - UniVLA: https://huggingface.co/qwbu/univla-7b-224-sft-libero
  - π0: https://storage.googleapis.com/openpi-assets/checkpoints/pi0_libero (texto: "multiple RGB images"; uso de câmera de punho não especificado)
  - π0-Fast: https://storage.googleapis.com/openpi-assets/checkpoints/pi0_fast_libero
  - RIPT-VLA: https://huggingface.co/tanshh97/RIPT_VLA (base OpenVLA-OFT)
  - Câmera de punho: explicitamente com OpenVLA-OFT; sem câmera de punho: OpenVLA-OFT_w. Os demais: não informado.
- **Perturbação aplicada:**
  - Câmera: C1 distância 1,01× a 2,00× o valor original; C2 posição em esfera, azimute e elevação "within 15∘–75∘ cones"; C3 orientação (yaw, pitch, roll) de 2° a 10°.
  - Estado inicial do robô: magnitudes de perturbação das juntas de 0,1 a 0,5 ("Perturbation magnitudes are valued from 0.1 to 0.5."); unidade não informada.
  - Layout: O1 adiciona n objetos não vistos (de 416); O2 perturba posição (x, y, z) e orientação (pitch, yaw, roll) do objeto alvo; valores em cm ou metros: não informado.
  - Fundo: 950 texturas (B1), textura da superfície (B2).
  - Luz: cor difusa (RGB), direção, especular e sombras (L1 a L4).
  - Ruído (Tabela 5): motion blur r de 5 a 35, σ de 2 a 20, θ ~ U(−45°, 45°); Gaussian blur σ de 1 a 10; zoom blur de [1, 1.11, 0.01] a [1, 1.56, 0.03]; fog α de 0,5 a 5,0 e β de 3,0 a 1,3; glass blur σ de 0,5 a 2,5, δ de 1 a 5, iterações de 3 a 1.
  - Linguagem: reescrita por LLM em R1 (distração), R2 (senso comum), R3 (cadeia de raciocínio).
  - Níveis de dificuldade L1 a L5 definidos pelo número de modelos (de quatro: OpenVLA-OFT, π0, π0-fast, UniVLA) que resolvem a tarefa.
- **Protocolo:** Número de episódios por condição na Tabela 1: não informado. Nos experimentos de composição, "2000 independent repeated experiments" e "recording the success rate over 2000 repeated trials". Sementes: não informado. Limite de passos: não informado. Total de rollouts: não informado; o benchmark tem 10.030 tarefas, e o conjunto de treino tem 22.400 trajetórias coletadas, das quais mais de 20.000 retidas (Apêndice D.3).
- **Métricas:**
  - Taxa de sucesso (%) por dimensão e modelo, e a queda absoluta em relação ao original (Tabela 1; "the absolute performance drop").
  - Taxa de sucesso condicionada: s(D_i = d_i, D_j = d_j) = P(Y = 1 | D_i = d_i, D_j = d_j), com Y = 1 para sucesso.
  - Gap de composicionalidade: Δ_ij = Cov(D_i, D_j | Y = 1) = p(D_i = 1, D_j = 1 | Y = 1) − p(D_i = 1 | Y = 1) · p(D_j = 1 | Y = 1). Δ_ij < 0 indica interação negativa.
  - Níveis de dificuldade L1 a L5, definidos acima.
- **Estatística:** teste qui-quadrado de independência para tabelas 2×2 (graus de liberdade 1). Tabela 9 com χ² e p-valor para pares de perturbações (por exemplo, Env × Camera: χ² = 26,1; p = 3,33e-07). Intervalos de confiança: não informado.
- **Resultados principais:**
  1. Resumo: queda "from 95% to below 30% under modest perturbations" para viewpoint de câmera e estado inicial.
  2. Tabela 1, OpenVLA-OFT (original 97,1): câmera 59,7; robô 37,2; linguagem 81,5; luz 85,8; fundo 92,4; ruído 76,7; layout 77,1.
  3. Tabela 1, π0 (original 94,2): câmera 15,8; robô 6,6; linguagem 61,0.
  4. Tabela 2 (treino com dados generalizados, OpenVLA-OFT_m como base): total 79,5% contra 67,9%; câmera 92,8% contra 55,6% (↑37,2 pontos).
  5. Tabela 8 (pares): câmera isolada 57,30; robô isolado 39,10; câmera com robô 19,05.
  6. Seção 3, condição 3rd-black (ver texto): acurácias de 43,6; 43,0 e 67,3 para três modelos não nomeados no trecho.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - Câmera: a câmera é a dimensão mais sensível. OpenVLA-OFT com câmera de punho cai 37,4 pontos em câmera (97,1 para 59,7), e OpenVLA-OFT_w (só terceira pessoa) cai a 16,8 em câmera. Finding 4: modelos com câmera de punho "demonstrate superior generalization, especially to camera viewpoint changes".
  - Referencial e profundidade: as variações C1 (distância) e C3 (orientação) existem, mas o texto não reporta resultados separados por sub-dimensão: não informado.
  - Tamanho: não há perturbação de tamanho do objeto na lista de dimensões: não informado.
  - Memorização e posição: Finding 5, "Current VLAs exhibit positional bias rather than genuine semantic understanding of objects", com base em Figura 1 (qualitativo; os valores da figura não aparecem no texto). Finding 7: "the model's success rate dropped nearly to zero" nas tarefas com alvo trocado (sem tabela numérica no texto).
  - Câmera de punho e iluminação: Finding 6, "Models lacking wrist-camera inputs show significantly greater vulnerability to lighting variations."
- **O que NÃO faz:**
  - (a) Não mede direção nem forma do erro de alcance; mede só taxa de sucesso e, no caso da linguagem, se a ação original é repetida (qualitativo, Apêndice E).
  - (b) Varia a câmera por azimute, elevação e orientação (C2 e C3), mas avalia só sucesso, não se o erro gira com a câmera.
  - (c) Não varia nem mede o tamanho do objeto como dimensão de perturbação.
- **Limitações declaradas:** não informado. O texto não tem seção de limitações; a Conclusão (Seção 8) não lista limitações.
- **Código/dados:** https://sylvestf.github.io/LIBERO-plus/ ; https://github.com/sylvestf/LIBERO-plus ; https://huggingface.co/collections/Sylvest/libero-plus
- **Trechos de prova:**
  1. "We perform a systematic vulnerability analysis by introducing controlled perturbations across seven dimensions"
  2. "performance dropping from 95% to below 30% under modest perturbations"
  3. "Across all perturbation factors, current VLAs exhibit brittle generalization."
  4. "Models are most vulnerable to changes in camera viewpoint and robot initial state"
  5. "We perform 2000 independent repeated experiments to ensure high statistical significance."
  6. "Current VLAs exhibit positional bias rather than genuine semantic understanding of objects."
  7. "Models lacking wrist-camera inputs show significantly greater vulnerability to lighting variations."
  8. "Perturbation magnitudes are valued from 0.1 to 0.5."
  9. "Camera distances are valued among 1.01× to 2.00× the original value."
  10. "Generalization is intrinsically non-decomposable."

---

## 2603.02139 — Rethinking Camera Choice: An Empirical Study on Fisheye Camera Properties in Robotic Manipulation
- **Autores e data:** Xue et al. (Han Xue, primeiro autor; último autor Chuan Wen, Southeast University); submetido em 2 Mar 2026
- **Pergunta/objetivo:** Verificar se câmeras fisheye de pulso melhoram o aprendizado por imitação em três eixos: localização espacial (RQ1), generalização entre cenas (RQ2) e generalização entre hardware, isto é, entre lentes com parâmetros intrínsecos diferentes (RQ3).
- **Simulador:** MuJoCo (versão não informada), com modelo de câmera fisheye implementado pelos autores (dois estágios: cubemap, equirretangular, projeção fisheye, inspirado em OmniCV-Lib). Controlador: não informado (ações delta no Robomimic; ações relativas no robô real, seguindo UMI). Resolução das imagens: 128×128 na simulação; 224×224 no robô real.
- **Benchmarks e suítes:** Robomimic ([29]) e MimicGen ([28]), adaptados para renderizar fisheye. No robô real, três tarefas próprias.
- **Tasks exatas:** seis tasks de simulação, com instruções em inglês conforme Figura S1:
  - Square: "grasp the yellow square block and insert it into the yellow target slot."
  - Tool Hang: "insert the needle-shaped hook and hang the tool."
  - Coffee: "place the coffee pod into the machine and close the lid."
  - Threading: "grasp the needle and insert it into the pinhole."
  - Assembly: "insert two irregular blocks in sequence."
  - Mug Cleanup: "open the drawer, place the mug inside, and close it."

  Robô real (Seção 3.5 e Figura 5): Pick Cup ("The goal is to pick up a cup and place it upright onto a coaster."); Fold Towel ("perform two consecutive folds on a towel"); Hang Chinese Knot ("hang a Chinese knot onto a designated hook on a stand").
- **Objetos:** sim: bloco quadrado amarelo e slot-alvo; gancho em forma de agulha e ferramenta (Tool Hang); cápsula de café e máquina com tampa; agulha e pinhole; dois blocos irregulares; caneca e gaveta. Real: copo e descanso (coaster); toalha; nó chinês e gancho em suporte.
- **Robô real:** Flexiv Rizon 4 com pinça DH AG-160-95; teleoperação com Meta Quest 3. Câmeras: uma câmera de pulso pinhole (60° FoV) e uma fisheye de pulso (180° FoV); sem câmera de terceira vista. Tarefas: Pick Cup, Fold Towel, Hang Chinese Knot. Número de tentativas: 20 por configuração.
- **Modelos/checkpoints testados:** Diffusion Policy [4] com U-Net1D condicional; encoder ResNet-18 sem pré-treino (sim) e CLIP ViT-B/16 (real). π0.5 [2] usado em validação real zero-shot e em Tabela S9. Origem dos pesos: não informada. Câmera de punho: sim, todos os experimentos principais usam câmera de pulso; a configuração de terceira vista aparece só no Apêndice D.5, em simulação.
- **Perturbação aplicada:**
  - RQ1: fundo com pouca textura (cor sólida) contra fundo rico em textura.
  - RQ2: número de cenas de treino N = {1, 8, 16, 32} em simulação (testes em 5 cenas não vistas); N = {1, 2, 4, 6, 8} no robô real (testes em 4 cenas não vistas).
  - RQ3 (simulação): lentes EUCM e DS com focal e distorção diferentes; Param 1 a Param 5 têm focal 60, 50, 45, 45 e 35, com parâmetros de forma e distorção listados na Tabela S8. Treino com "Seen Param" (EUCM, focal 45).
  - RQ3 (real): lente Narrow (150°) e Wide (220°) contra 180° de treino; escala de recorte S ∈ [0.7, 1.3] aplicada na entrada.
  - Aumento RSA: fator de escala s ~ U(0.7, 1.3) por imagem.
  - Câmeras em simulação: pinhole de 90° e fisheye de 235°; uma ou duas câmeras de pulso (a segunda em posição oposta, pos="−0.05 0 0").
- **Protocolo:** sim: melhor checkpoint durante o treino, avaliado em 50 rollouts; Coffee com 500 trajetórias fixas em todas as variantes de N. Robô real: volume total fixo, Pick Cup com 200 trajetórias (N = 1 usa 200 de uma cena; N = 8 usa 25 de cada uma das 8 cenas). Sementes: não informadas. Limite de passos: não informado. Total de rollouts: não informado de forma consolidada.
- **Métricas:**
  - Simulação: Success Rate (SR).
  - Real: Normalized Score = pontos obtidos / número total de estágios, com pontos por estágio: Pick Cup 0 / 0.5 / 1.0; Fold Towel 0.25 / 0.5 / 0.75 / 1.0; Hang Chinese Knot 0 / 1.0 (Apêndice C.2).
  - Localização (RQ1): erro de translação (cm) e rotação (graus) de um MLP treinado sobre o encoder para prever o estado proprioceptivo, em conjunto de teste de 30 trajetórias por tarefa.
  - Escala (RQ3): desempenho em cada S (Tabela S9; Figura S9).
- **Estatística:** não há intervalos de confiança, testes de hipótese nem múltiplas sementes reportadas. As afirmações "conclusive" e "significantly" do texto não estão acompanhadas de teste estatístico.
- **Resultados principais:**
  1. Simulação, RQ1 (Tabela 1, média de 6 tarefas): pinhole simples passa de 0.31 (fundo pobre) para 0.34 (rico); fisheye simples de 0.57 para 0.66.
  2. Robô real, RQ1: ganho médio de +0.39 com fisheye contra +0.18 com pinhole ao passar de fundo pobre para rico.
  3. Erro de translação com fundo rico (Tabela 2, Pick Cup): pinhole 5.367 cm; fisheye 2.362 cm. Erro de rotação, Pick Cup: pinhole 7.612°; fisheye 3.394°.
  4. Robô real, sem proprioceptivo (Tabela S4, média de 3 tarefas): fisheye 0.67 contra 0.37 do pinhole; em Fold Towel, 0.70 contra 0.32.
  5. Simulação, RQ3 (Tabela S9, Diffusion Policy): RSA contra padrão em S = 0.70, 0.725 contra 0.000; em S = 1.30, 0.650 contra 0.500.
  6. Robô real, RQ3 (Tabela S10): lente Wide (220°), baseline 0.0025 contra RSA 0.6000; lente Narrow (150°), 0.5000 contra 0.9500.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - *Direção do erro:* o texto descreve, sem medir como vetor, que escala maior (zoom-in, S = 0.7) faz o robô agarrar em profundidade mais rasa (subestima a profundidade); escala menor (zoom-out, S = 1.3) faz agarrar em profundidade mais funda (superestima), com colisões. Isso é qualitativo (Figura S10).
  - *Câmera:* a câmera é de pulso, então se move com a pinça. Compara pinhole (60° na real, 90° na simulação) com fisheye (180° na real, 235° na simulação). Não gira a câmera para testar se o erro gira.
  - *Referencial:* a política é "state-free", com ação relativa (ao primeiro quadro do chunk); o paper afirma que isso favorece a generalização espacial, sem teste de referencial específico.
  - *Profundidade:* a profundidade é inferida pela escala relativa do objeto e da pinça; o paper não mede erro de profundidade em cm nas tarefas de manipulação, só o erro de proprioceptivo.
  - *Tamanho:* o tamanho aparente muda por lente e por recorte (crop). O objeto físico não muda de tamanho. O paper conclui que a política superajusta a escala absoluta em pixels.
  - *Memorização:* o paper usa volume fixo e cenas de teste não vistas (agrupamento por CLIP + K-Means para escolher cenas de teste) para separar diversidade de quantidade de dados. A memorização como hipótese é tratada no Apêndice E.1.
- **O que NÃO faz:**
  - Medir direção ou forma do erro de alcance: não mede. O erro de profundidade é descrito qualitativamente (Figura S10), sem vetor de erro nem medida em cm.
  - Girar a câmera e ver se o erro gira: não faz.
  - Mudar o tamanho do objeto: não altera o objeto. Varia a escala aparente com lentes simuladas (EUCM/DS) e com recorte de imagem (S ∈ [0.7, 1.3]).
- **Limitações declaradas:** não há seção de limitações própria. O texto cita: avaliar muitos hardwares no mundo real é caro, por isso a validação de RQ3 é feita principalmente em simulação; a diferença entre simulação e mundo real é atribuída ao encoder (ResNet-18 vs CLIP) e à complexidade visual do fundo, sem teste separado.
- **Código/dados:** "More results and videos are available on https://robo-fisheye.github.io/." Código não citado de forma explícita.
- **Trechos de prova:**
  1. "Fisheye cameras enhance spatial localization, but this is dependent on intra-scene complexity." (Seção 1)
  2. "Random Scale Augmentation (RSA) are effective at mitigating this performance drop." (Seção 1)
  3. "Crucially, Fig. 6 shows this performance gain is more significant for the fisheye camera in the real world" (Seção 4.1)
  4. "the fisheye camera in a feature-rich environment achieves the best performance by a large margin (e.g. 1.73 cm translation error)" (Seção 4.1) — ver problema abaixo.
  5. "rapidly exceeds 95% when trained with just eight diverse scenes" (Seção 4.2)
  6. "For the Single Pinhole configuration, the mean success rate plummets from 0.62 to 0.34 (a drop of 45%)." (Apêndice D.3)
  7. "RSA increases the score from 0.5000 to 0.9500." (Apêndice F.5)
  8. "causes the success rate to plummet to 0.0" (Apêndice F.3)

- **Problemas encontrados na extração:**
  - Seção 4.1 diz "1.73 cm translation error" para a câmera fisheye com fundo rico. A Tabela 2 não tem esse valor: fisheye rico dá 2.362 (Pick Cup), 2.908 (Fold Towel) e 5.143 cm (Hang Chinese Knot). Não encontrei 1.73 em nenhuma tabela.
  - Seção 4.2 diz que a taxa de sucesso real "exceeds 95%", mas a métrica real é Normalized Score, e a Figura 8 não tem valores em texto para conferir.
  - Apêndice F.4 diz "at a scale factor of S=0.85, the RSA-trained Diffusion Policy achieves a score of 0.950, whereas Standard Aug. yields 0.350", mas a Tabela S9 não tem coluna S = 0.85. O valor 0.950 está na coluna "Param 1" e o 0.350 também nela; a tabela tem colunas S = 0.70, Param 1, S = 1.0, S = 1.15 e S = 1.30.
  - As médias da Tabela 1 conferem com as tarefas (por exemplo, pinhole simples pobre: 0.31; fisheye simples rico: 0.66), verificado por cálculo.

---

## 2603.19233 — Not All Features Are Created Equal: A Mechanistic Study of Vision-Language-Action Models
- **Autores e data:** Bryce Grant et al. (primeiro autor: Bryce Grant; autores: Xijia Zhao, Peng Wang); submetido em 19 Mar 2026 (v1), última revisão em 23 Nov 2026 (v7)
- **Pergunta/objetivo:** Distinguir se a política segue a instrução e o objeto ou repete uma trajetória presa a coordenadas, injetando ativações de uma tarefa A numa cena B com tarefa B, e medir o papel dos caminhos VLM e expert.
- **Simulador:** LIBERO (Franka Panda), MetaWorld, SimplerEnv e ALOHA (para ACT). Versões: não informado. Controlador: o nativo de cada política (flow matching, regressão contínua, difusão ou CVAE). Resolução das imagens na simulação: não informado. No robô real (UR10e), as câmeras foram gravadas a 320×180.
- **Benchmarks e suítes:** LIBERO (Spatial, Object, Goal, Long; 4 suítes, 40 tarefas); MetaWorld (50 tarefas, 4 níveis de dificuldade); SimplerEnv (10 tarefas, 2 embodiments); ALOHA (2 tarefas bimanuais: TransferCube e Insertion).
- **Tasks exatas:** O paper não lista todas as tasks com instruções. Cita nominalmente:
  - "pick up the cup" (exemplo de conceito de tarefa, §4.3).
  - "Move slowly", "Don’t pick up X", "Pick up the red cup and put it behind the blue bowl" (exemplos de prompt; este último aparece só como exemplo de prompt mais complexo, não como task executada).
  - Tarefas do UR10e: "under the prompt to stack the blocks", com transferência de plushie para bowl e de bloco cinza para bloco azul (texto: "plushie-in-bowl to gray-on-blue stacking"). São 7 tarefas de mesa, sem lista nominal completa.
  - Tarefas de LIBERO citadas por motor primitives: OPEN, PUSH, PUT, INTERACT (conceitos, não instruções).
  - SimplerEnv: "WidowX stack-cube" (grayscale). SmolVLA: "button-press" (spatial).
  - ALOHA: TransferCube e Insertion.
  - Suíte inteira usada sem listar tasks por instrução: LIBERO e MetaWorld.
- **Objetos:** alphabet soup, basket, cup, bowl, wine bottle, stove, plushie, blocos (cinza e azul), e os conceitos BOWL, WINE_BOTTLE e STOVE. A abstração cita "alphabet soup" e "basket". Lista completa: não informado.
- **Robô real:** UR10e (Universal Robots), com duas câmeras externas e uma câmera de punho, a 320×180. 7 tarefas de mesa, 30 tentativas por tarefa, 210 no total (linha base de 76,2%, 160/210). Modelo: π0.5 ajustado por 20 mil passos em 335 episódios teleoperados (60.416 quadros a 15 Hz). Câmera de punho: sim.
- **Modelos/checkpoints testados:**
  - π0.5 (Physical Intelligence, 2025; 3B), checkpoint base `pi05_libero_base` para o treino de LIBERO-Goal; usado também no UR10e.
  - OpenVLA-OFT (Kim et al., 2025; 7B), checkpoint público.
  - X-VLA (Zheng et al., 2026; ~1B).
  - SmolVLA (Shukor et al., 2025; 450M), checkpoint LIBERO usado pelos autores.
  - GR00T N1.5 (Bjorck et al., 2025; 3B), checkpoints públicos `Tacoin/GR00T-N1.5-3B-LIBERO-GOAL` e `liorbenhorin-nv/groot-libero_10-64_40000`; o checkpoint de spatial foi treinado pelos autores e tem 83,9% de base, abaixo da referência.
  - ACT (Zhao et al., 2023; 80M), controle sem linguagem, em ALOHA.
  - Câmera de punho: LIBERO tem câmera eye-in-hand (App. A.2); ACT usa observações multi-visão; para os demais modelos, não informado.
- **Perturbação aplicada:**
  - Injeção de ativações do resíduo em camadas escolhidas (ex.: expert L16 e L17), com 50 posições de tokens de ação. Parâmetro de dose α em {0; 0,25; 0,5; 0,75; 1}.
  - Injeção aleatória com a mesma norma (controle).
  - Prompts contrafactuais: correto, nulo (string vazia), negação, instrução motora, troca de objeto e troca temporal.
  - Objeto deslocado no mundo real em 10–15 cm; "as little as about a centimeter of displacement was sufficient to make the grasp fail".
  - Perturbações visuais: flips horizontal e vertical; rotações de 90°, 180° e 270° na imagem; recortes centrais de 50% e 75%; recorte centrado no objeto.
- **Protocolo:** Mais de 420.000 episódios de simulação e real em 12 tipos de experimento. Por condição: 20 a 50 episódios por tarefa (resultados principais), 5 por tarefa nas primeiras varreduras e 3 por tarefa na triagem de OFT. Duração máxima: 300 passos (App. D.8). Sementes: 42 no n=200; 3 sementes de inicialização no teste de semente; a cada condição são pareadas as mesmas sementes de simulador. Rollouts reais no UR10e: 210 de linha base (7 tarefas × 30); injeção dirigida com 26 e 26 tentativas; controles sem injeção com 24 e 25; controles de direção aleatória com 25 e 23; deslocamento de objeto com 50 tentativas (25 por direção).
- **Métricas:**
  - Cosseno de ação: cos(a_X, a_Y) = ⟨a_X, a_Y⟩ / (‖a_X‖‖a_Y‖), sobre vetores de ação por token completos.
  - Taxa de sobrescrita (override) com banda de empate: OR = Pr[Δt > τ | |Δt| > τ], com Δt = cos(a_B|A-inj, a_A) − cos(a_B|A-inj, a_B) e τ = 0,05.
  - Sobrescrita com empates incluídos: Pr[Δt > 0] sobre todos os passos.
  - Taxa de sucesso e variação ΔSR = SR_intervenção − SR_linha de base.
  - Dominância de origem por DTW: fração de episódios com DTW(x_B|A-inj, x_A) < DTW(x_B|A-inj, x_B), normalizado pelo comprimento do caminho.
  - Score de conceito: score_f = d_f × freq_f (d de Cohen de cada feature, vezes a frequência entre as top-k ativas).
  - Erro quadrático normalizado de reconstrução do SAE e R².
- **Estatística:** Intervalos de Wilson e IC de 95% (Tab. 5, 10, 18); teste exato de Fisher (p reportado); teste z de duas proporções; ANOVA com η² para a posição final por nome do objeto (p=0,247 em libero_object); teste de Fisher por dose. Validação do probe por CV.
- **Resultados principais:**
  1. Sobrescrita por injeção em π0.5: 99,6% dos episódios seguem a trajetória da tarefa de origem (n=1.968; IC 99,2–99,8 com empates). Em SmolVLA cai para 52,1% e em GR00T N1.5 para 57,0%.
  2. UR10e, injeção dirigida: 26/26 (100%) em uma direção e 18/26 (69,2%) na outra, contra 0/24 e 0/25 sem injeção e 0/25 e 1/23 com direção aleatória.
  3. Objeto deslocado 10–15 cm no UR10e: 50/50 trials foram para as coordenadas gravadas, e a pinça fechou em ar vazio.
  4. π0.5 com prompt nulo: 31,6% em libero_object contra 91,0% de base; em libero_goal, 5,8% contra 92,6%.
  5. Dominância por DTW no libero_goal: 90,7% (n=270) e libero_spatial: 86,4% (n=44). Em libero_10 cai para 45,8%.
  6. Visão: flips horizontais e verticais zeram todos os modelos testados (0%); recorte centrado no objeto dá 60%, contra 0–20% em recortes estáticos.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - *Direção (trajetória):* a trajetória injetada vai para as posições da tarefa de origem. Dominância de origem medida pelo cosseno é de 96,4% em OFT (pool de 1.079 episódios), e pelo DTW, 90,7% no libero_goal. Não é medida a direção do erro de alcance em relação ao alvo.
  - *Câmera:* o paper rotaciona as imagens (90°, 180°, 270°) e reporta que flips zeram todos os modelos. Não gira a câmera física.
  - *Referencial:* o paper afirma que o programa motor é "bound directly to absolute workspace coordinates". Mas admite que não testou uma transformação rígida do mundo inteiro, então não separa referencial absoluto de relativo à cena.
  - *Profundidade:* não informado.
  - *Tamanho:* não informado.
  - *Memorização / dados:* o paper não mede memorização diretamente, mas reduz o treino para 10% de LIBERO-Goal (168 episódios) e a sobrescrita continua em 54/54, com o controle embaralhado em 38/54 (70,4%); com 100% de dados, 40/54 (74,1%). Isso sugere que a ligação não é um efeito de pouco dado.
- **O que NÃO faz:**
  - Medir a direção ou a forma do erro de alcance em relação ao alvo: não faz. Mede a trajetória (cosseno e DTW) em relação à tarefa de origem e de destino.
  - Girar a câmera e ver se o erro gira: não faz. Rotaciona a imagem (90°, 180°, 270°) como perturbação de entrada, sem medir como o erro gira.
  - Mudar o tamanho do objeto: não faz.
- **Limitações declaradas:** Seção 4.8 e App. B: "Simulation carries all cross-architecture results, and hardware covers a single model and task pair". O paper também diz que não testou rigidez de referencial (transformação do mundo), que o conjunto de prompts é básico (negação, nulo e troca) e que as features do SAE não são totalmente desembaraçadas. Os resultados de dinâmica de fase no UR10e não controlam o ruído de amostragem do fluxo na simulação (App. O).
- **Código/dados:** https://github.com/CWRU-AISM/action-atlas; plataforma https://action-atlas.com; coleção no HuggingFace https://huggingface.co/collections/bag100/action-atlas.
- **Trechos de prova:**
  1. "causes π0.5 to reproduce task A’s motor trajectory during 99.6% of episodes"
  2. "it diminishes to 52.1% on SmolVLA where the interleaved fusion attenuates it"
  3. "during 26/26 rollouts in one orientation and 18/26 rollouts in another"
  4. "closing its hand at empty air if none does"
  5. "An injected episode lacks understanding and awareness of the visible scene and instead, it is bound directly to absolute workspace coordinates."
  6. "The VLM selects the coordinate-bound motor program and the expert binds it to coordinates"
  7. "Horizontal and vertical flips break all models tested (0% success)"
  8. "Object-centric cropping (centering on the manipulation target) outperforms static crops"
  9. "under the prompt to stack the blocks"
  10. "it completes the task 96.7% of the time"

---

## 2605.24642 — Understanding the Impact of Geometric Foundation Models on Vision-Language-Action Models
- **Autores e data:** Yang et al. (Yurou Yang, primeiro autor; último autor Luca Carlone; Amazon Personal Robotics Group, UT Austin e MIT); submetido em 23 May 2026
- **Pergunta/objetivo:** Verificar se VLAs modernas (GR00T-N1.5) já têm entendimento geométrico suficiente (sondagem linear de profundidade), comparar três formas de injetar tokens do VGGT na VLA e medir se isso melhora a manipulação.
- **Simulador:** RoboCasa e LIBERO (simuladores não nomeados com versão no texto; o RoboCasa é descrito como "large-scale simulation benchmark" sem nome do motor). Controlador: não informado. Resolução das imagens: não informada ("relatively low-resolution camera renderings").
- **Benchmarks e suítes:** RoboCasa [33] (8 tarefas de pick-and-place); LIBERO [31] (LIBERO-SPATIAL, LIBERO-OBJECT, LIBERO-10 e LIBERO-90; LIBERO-GOAL excluído por problema conhecido do GR00T); avaliação real com robô humanoide Unitree G1. Sondagem linear em NYU Depth V2 (versão de [47]), com 24.000 pares de treino e 645 de validação.
- **Tasks exatas:** RoboCasa, nomes exatos do texto: PnPCabToCounter, PnPCounterToCab, PnPCounterToMicrowave, PnPCounterToSink, PnPCounterToStove, PnPMicrowaveToCounter, PnPSinkToCounter, PnPStoveToCounter. As instruções em inglês não são listadas; o texto só explica que "PnPCabToCounter indicates a Pick-and-Place (PnP) task that moves an object from the cabinet to the kitchen counter". LIBERO: as quatro suítes são citadas pelo nome, sem lista de tasks individuais. Real G1: pick-and-place de bottle, ball e box; o prompt "first commands the robot to pick up the object, and then to drop if off on the table".
- **Objetos:** RoboCasa: objetos em cozinha (exemplo "Ladle" nos testes de aparência, Apêndice E.5). LIBERO: não listados. Real: garrafa (bottle), bola (ball) e caixa (box), com variações de caixa pequena de madeira a caixa de cereal maior.
- **Robô real:** Unitree G1 humanoide; tarefas pick-and-place de três classes de objeto; 90 testes no total, com posição e orientação randomizadas. Câmeras: não especificadas no texto.
- **Modelos/checkpoints testados:** GR00T-N1.5 [3] (base); Early Fusion e Late Fusion (protótipos dos autores sobre GR00T, usando VGGT [45]); Spatial Forcing [29] adaptado ao GR00T (originalmente implementado em OpenVLA e π0). Baselines da Tabela 2, copiados da literatura: DP3 [50], Pi0 [6], Pi0-Fast [36], RS-CL [26], DP-VLA [18], GR00T N1 [4], Video Policy [22]. Versões mid-trained de Early Fusion e GR00T. Câmera de punho: sim, em RoboCasa (esquerda, direita e punho) e LIBERO (primária e punho); o teste de câmera única usa só a câmera esquerda.
- **Perturbação aplicada:** (i) câmera única (esquerda) em RoboCasa, sem mid-training; (ii) aparência do objeto alvo randomizada (ex.: Ladle em magenta ou verde), com geometria fixa (Apêndice E.5); (iii) qualidade do VGGT, medida pelo RMSE de profundidade por episódio (Seção 5.5). Não há perturbação de altura, ângulo ou tamanho do objeto.
- **Protocolo:** RoboCasa: 5 episódios por task × 15 trials = 75 por task; total de 600 experimentos. LIBERO: 500 trials por task. Real G1: 90 testes. Checkpoints avaliados nas épocas 1, 5, 10, 15, 18, 20, 25, 30, 40, 50, 60, 70, 80, 90, 100, com reporte do melhor. Sementes: fixas em 42 para a avaliação. Limite de passos: não informado. Treino: 100 épocas em A100; mid-training de 10 épocas mais 50 de fine-tuning por task.
- **Métricas:**
  - Taxa de sucesso: episódio bem-sucedido quando todos os estágios passam (Approach, Grasp, Lift, Placement).
  - Sondagem de profundidade: RMSE [m] (menor é melhor) e δ1 (fração de pixels com predição a 25% do valor real), com perda SILog no treino da sonda.
  - Sondagem de normais: erro angular médio e mediano, e fração com erro menor que 30°.
  - Correlação de Spearman entre RMSE de profundidade do VGGT e taxa de sucesso por episódio.
- **Estatística:** teste de McNemar bilateral pareado. Para b + c < 25, teste binomial exato; senão, qui-quadrado com correção de Yates. p-valores são calculados contra o baseline GR00T-N1.5, e a coluna "Average" é recalculada sobre todas as tarefas (não é média dos p-valores). Não há intervalos de confiança reportados na tabela principal.
- **Resultados principais:**
  1. Sondagem (Tabela 1): RMSE [m] e δ1: GR00T encoder de visão 0.92 / 0.51; GR00T VLM 0.73 / 0.63; VGGT 0.41 / 0.89; Early Fusion 0.44 / 0.88; Late Fusion 0.45 / 0.87.
  2. RoboCasa, média de 8 tarefas (Tabela 2): GR00T-N1.5 71.7%; Early Fusion 69.7% (p = 0.399); Late Fusion 71.0% (p = 0.806); Spatial Forcing 68.3% (p = 0.154); Early Fusion mid-trained 75.2% (p = 0.104).
  3. Câmera única (Tabela 4): Early Fusion 21.5% contra 17.2% do GR00T (p = 0.030).
  4. Real G1 (Tabela 3): taxa de sucesso total 27.78% (Early Fusion, p = 0.511) e 25.56% (Late Fusion) contra 22.22% do GR00T; estágio Approach de 84.44% contra 57.78% (p < 0.001) no Early Fusion.
  5. LIBERO (Tabela A.3): GR00T média 87.9%; Early Fusion 86.6% (p = 0.138); Late Fusion 90.9% (p = 0.561); Spatial Forcing 91.5% (p = 0.295).
  6. Correlação entre erro de profundidade do VGGT e sucesso em RoboCasa: ρ = −0.202, descrita como "mild negative correlation".
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - *Direção do erro:* não medida como vetor. O paper não analisa a direção do erro de alcance.
  - *Câmera:* testa número de câmeras (três em RoboCasa; câmera única esquerda); sem câmera única, a vantagem do Early Fusion aumenta (21.5% contra 17.2%).
  - *Referencial:* não testado.
  - *Profundidade:* o principal achado: a VLA perde informação de profundidade antes da saída do encoder ("GR00T-N1.5 is not able to retain depth information"), enquanto o VGGT tem RMSE 0.41 m.
  - *Tamanho:* não testado. Menciona objetos pequenos (ball e box pequenos) em que o Early Fusion pega melhor, mas sem variação controlada de tamanho.
  - *Memorização:* não medida diretamente. O Apêndice E.5 testa invariância à aparência do objeto alvo, com a tarefa mantendo a geometria; o texto diz que a aparência não é um desafio particular para nenhum dos dois.
- **O que NÃO faz:**
  - Medir a direção ou a forma do erro de alcance: não faz.
  - Girar a câmera para ver se o erro gira: não faz.
  - Mudar o tamanho do objeto: não faz. Muda só a aparência (cor), não a escala.
- **Limitações declaradas:** os resultados são limitados ao par GR00T-N1.5 e VGGT ("we cannot generalize our conclusions beyond the combination we tested"). A maioria dos resultados é simulada, e algumas simulações estão saturadas. Não foram testados outros hiperparâmetros, como a camada do Spatial Forcing. As diferenças de p-valor não são binárias e deixam margem de erro.
- **Código/dados:** não informado no texto (não há URL de código).
- **Trechos de prova:**
  1. "First of all, the results are limited to our choice of VLA (GR00T-N1.5) and GFM (VGGT)." (Seção 6)
  2. "In practice, we observed the Early Fusion approach to more reliably grasp small objects" (Seção 5.2)
  3. "the success rate of the approach stage is statistically better than baseline for the Early Fusion model" (Seção 5.2)
  4. "Task-level finetuning of geometric VLAs combining GR00T-N1.5 and VGGT does not lead to a statistically significant increase in the success rate." (Seção 5.2)
  5. "becomes better than baseline (in a statistically significant manner)" (Seção 5.3) — ver problema abaixo.
  6. "compute the Spearman correlation coefficient and obtain ρ=−0.202" (Seção 5.5)
  7. "the advantage of Early Fusion becomes more pronounced (21.5% vs. 17.2% for the baseline)" (Seção 5.4)
  8. "e.g., 69.7% for Early Fusion vs. 71.2% for the baseline" (Seção 5.2) — ver problema abaixo.

- **Problemas encontrados na extração:**
  - Seção 5.2 diz que a média do GR00T-N1.5 em RoboCasa é 71.2%, mas a Tabela 2 mostra 71.7%.
  - Seção 5.3 diz que o Early Fusion mid-trained é "better than baseline (in a statistically significant manner)". Na Tabela 2 o p da média é 0.104; na Tabela A.4 (contra GR00T mid-trained) é 0.168. A significância aparece só em algumas tarefas individuais (por exemplo, SinkToCtr, p = 0.023 na Tabela 2). A afirmação de significância na média não se sustenta pelas tabelas.
  - No robô real, a melhora no estágio Approach do Early Fusion (p < 0.001) é significativa, mas a taxa total (27.78%, p = 0.511) não é. O takeaway da Seção 5.2 diz que o Early Fusion "appears to be more promising in real world experiments", sem separar as duas medidas.
  - O ρ = −0.202 (Seção 5.5) não vem com teste de significância nem intervalo; o paper o descreve só como correlação "mild".

---

## 2605.28736 — Imitation Learning for Robot Assistance in Open Surgery: A Multi-Policy Evaluation on Suture Following
- **Autores e data:** Wang et al. (Xucheng Wang; Harvard Medical School); submetido em 27 Mai 2026 (v1), revisado em 26 Jul 2026 (v2)
- **Pergunta/objetivo:** Avaliar pela primeira vez se políticas de imitação de uso geral (ACT, Diffusion Policy, SmolVLA, π0) conseguem executar a tarefa de assistente de sutura em cirurgia aberta, seguir o fio e puxá-lo, com um braço robótico de código aberto de baixo custo.
- **Simulador:** Nenhum. Experimentos em hardware real: braço SO-101 seguidor (LeRobot), com braço líder para teleoperação. Controladores: receitas padrão do LeRobot para cada arquitetura. Resolução das imagens: não informado.
- **Benchmarks e suítes:** Nenhum benchmark padrão. Benchmark próprio de "suture following" com 20 episódios de teste por modelo. Citados só como trabalho relacionado: JIGSAWS, SurRoL, ORBIT-Surgical e SurgicAI (cirurgia, simulação ou dVRK). LIBERO e Meta-World são citados só para comparar o ranking de SmolVLA e π0.
- **Tasks exatas:** Uma única task, suture following. Definição do texto: "given a suture thread trailing from a sutured section of a silicone tissue phantom, the robot must visually locate the thread, grasp it, and pull it taut." Instrução em linguagem natural: não informado (o texto não cita instrução textual).
- **Objetos:** Almofada de pele de silicone (tissue phantom), fio de sutura cirúrgica de seda 3/0 em configuração contínua, campo azul de cirurgia (drape) e, na condição de fundo randomizado, mesa, instrumentos e bagunça do laboratório.
- **Robô real:** SO-101 seguidor (5 juntas revolutas e pinça de 1 GDL com 6 servos), mais braço líder para teleoperação. Duas webcams USB a 10 Hz (câmera de punho/"on-arm" e câmera lateral fixa). Dados: 160 demonstrações teleoperadas, 32.374 quadros. Avaliação: 20 episódios por modelo. Teste in-loop: 5 rodadas de 5 pontos cada (25 pontos) com um cirurgião.
- **Modelos/checkpoints testados:**
  - ACT: ResNet-18, cerca de 52 M parâmetros, treinado do zero, receita padrão do LeRobot, 30.000 passos, batch 32.
  - Diffusion Policy: encoder CNN, cerca de 263 M parâmetros, treinado do zero, 70.000 passos, batch 32.
  - π0: modelo VLA de fluxo, cerca de 3,5 B parâmetros, pré-treinado em dados multi-robô; PaliGemma congelado e só o action expert atualizado; 40.000 passos, batch 8.
  - SmolVLA: cerca de 450 M parâmetros, backbone visão-linguagem congelado, action expert atualizado; 50.000 passos, batch 32.
  - Câmera de punho: sim, todos os quatro recebem a câmera de punho ("on-arm") e a câmera lateral.
  - Checkpoints públicos: não informado no texto; o código, os dados e os pesos são liberados no GitHub.
- **Perturbação aplicada:**
  - Tamanho do dataset: 20%, 40%, 60%, 80% e 100% dos 160 episódios (32, 64, 96, 128 e 160).
  - Câmera: dupla (punho + lateral), só punho, só lateral (todas com 100% dos dados).
  - Fundo: no teste, o drape azul é removido e o fundo randomizado mostra a sala; o treino é sempre no fundo limpo.
  - Coleta: a direção do fio e a posição da almofada na mesa da sala de cirurgia variam entre episódios, sem valores em cm ou graus.
- **Protocolo:** 28 modelos treinados (5×4 de tamanho de dataset + 2×4 de câmera); 20 episódios de teste por modelo; o resumo fala em "32 configurations", sem reconciliar com os 28 modelos. Sementes: não informado. Limite de passos por episódio: não informado. Total de rollouts de teste: 28 × 20 = 560 (cálculo meu; o texto não dá o total). Teste in-loop: 5 rodadas (25 pontos). Tempo de execução: n = 20 por modelo na condição de base.
- **Métricas:**
  - Sucesso: "An episode is considered successful if the robot successfully acquires the suture thread in the gripper" (binário, por inspeção visual).
  - Erro lateral: o robô se aproxima com deslocamento horizontal grande, perdendo o fio (localização no plano da imagem).
  - Erro de profundidade: não alcança (undershoot) ou ultrapassa (overshoot) o fio no eixo de aproximação.
  - Quebra de tarefa (task breakdown): não inicia movimento; vai para região não relacionada; ou entra em loop repetitivo sem progresso.
  - Tempo de execução por episódio: média ± desvio padrão e intervalo, em segundos.
  - In-loop: rodada bem-sucedida só se os 5 pontos forem concluídos sem o cirurgião parar ou refazer a apresentação do fio; taxa de pontos concluídos.
  - Limiares em cm ou mm: não informados. O texto só diz "sub-centimeter precision".
- **Estatística:** Nenhuma no texto: sem intervalos de confiança, sem testes de significância. As oscilações não monotônicas são atribuídas a "sampling variance over 20 test trials".
- **Resultados principais:**
  - Linha de base (câmera dupla, 100% dos dados, fundo limpo): ACT 50%, Diffusion Policy 65%, SmolVLA 65%, π0 75%.
  - Com 64 episódios, π0 já chega a 65%; ACT e Diffusion Policy precisam de mais dados (Fig. 2).
  - Fundo randomizado: π0 cai para 50% (−25 pp), SmolVLA para 40%, ACT para 10% e Diffusion Policy de 65% para 10% com 90% de quebras de tarefa.
  - Câmeras: só câmera de punho faz erro de profundidade subir a 40–65% em todas as políticas; só câmera lateral faz erro lateral ir a 30–45% (Tab. 1).
  - In-loop com π0: 23 de 25 pontos (92%); três rodadas de 5 completas e duas que falharam no quinto ponto.
  - Tempo por episódio: π0 6,6 ± 0,9 s; SmolVLA 10,9 ± 2,0 s; ACT 13,8 ± 1,6 s; Diffusion Policy 27,8 ± 9,1 s.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - Direção do erro: na linha de base, o erro de profundidade é o principal modo de falha (20–35% dos episódios); lateral 0–25%; quebra de tarefa 0%. Para π0: profundidade 20%, lateral 5%.
  - Câmera: segundo o texto, a câmera lateral "mainly supports depth estimation along the approach axis" e a câmera de punho "mainly supports fine lateral alignment". Com só câmera de punho, profundidade sobe a 40–65%; com só câmera lateral, erro lateral sobe a 30–45%.
  - Referencial: não testado. Nenhuma rotação de câmera ou de referencial.
  - Profundidade: o texto diz que é o gargalo principal (20–35% dos episódios mesmo com 160 demonstrações) e sugere câmeras estéreo ou de profundidade como trabalho futuro; não testado.
  - Tamanho: não testado. Não há variação de tamanho do fio ou da almofada.
  - Memorização: o texto só sugere (hipótese) que ACT "had latched onto background cues for depth"; não há medida direta de memorização.
- **O que NÃO faz:**
  - Medir direção/forma do erro de alcance: parcialmente. Classifica cada falha como lateral, profundidade (undershoot/overshoot) ou quebra, por inspeção visual, sem medida numérica em mm do vetor de erro.
  - Girar a câmera e ver se o erro gira: não. Só remove uma das câmeras; não gira nenhuma.
  - Mudar o tamanho do objeto: não.
  - Também não faz: estatística inferencial; avaliação com cirurgião-sujeito múltiplo; tecido biológico; baseline humano ou robótico ("no prior human or robotic performance baseline exists").
- **Limitações declaradas:**
  - Uma única subtarefa, em almofadas de silicone, não tecido biológico.
  - Uma só pessoa fez a teleoperação (estilo de movimento consistente); os autores apontam a necessidade de dados de vários operadores.
  - Profundidade é o principal erro residual; a pinça paralela deixa pouca tolerância em torno do fio.
  - Hardware fora de campo estéril; uso clínico exigiria campos e superfícies biocompatíveis.
  - Ensaio in-loop pequeno (5 rodadas) e com um cirurgião; a condição in-loop não é a mesma do protocolo controlado (o cirurgião pode corrigir pequenos desvios).
  - Sem baseline humano ou robótico de referência.
- **Código/dados:** https://github.com/rajpurkarlab/Suture_Follow_Evaluation (código, dados e pesos dos modelos).
- **Trechos de prova:**
  1. "with depth error as the dominant failure mode across all architectures"
  2. "We collect 160 teleoperated demonstrations (32,374 frames) on an open-source robot arm"
  3. "ACT performs the worst at 50% task success, Diffusion Policy and SmolVLA tie in the middle at 65%"
  4. "Even the strongest model, π0, fails almost exclusively due to depth errors (20%) rather than lateral mislocalization (5%)"
  5. "π0 retains 50% success"
  6. "On-arm only (no side camera) causes depth errors to spike for every policy"
  7. "the side camera mainly supports depth estimation along the approach axis"
  8. "Each model is evaluated over 20 test episodes"
  9. "yielding 23 of 25 (92%) individual stitches completed successfully"
  10. "from 65% to 10% with 90% of episodes ending in task breakdown"

---

## 2605.30161 — Why Far Looks Up: Probing Spatial Representation in Vision-Language Models
- **Autores e data:** Min et al. (Cheolhong Min, Seoul National University; último autor Jaesik Park); submetido em 28 May 2026
- **Pergunta/objetivo:** Verificar se VLMs confundem posição vertical na imagem com distância (entrelaçamento vertical-distância) e se a estrutura interna das representações espaciais prevê robustez.
- **Simulador:** Blender (versão não informada) para o SpatialTunnel. Controlador: não se aplica. Resolução das imagens: não informada.
- **Benchmarks e suítes:** SpatialTunnel (próprio, sintético, Blender); EmbSpatial-Bench [20]; CV-Bench [55], splits CV-Bench-2D e CV-Bench-3D; BLINK [23], splits Relative Depth e Spatial Relation. Para treino: SAT, RoboSpatial, SPAR-7M, RefSpatial, PRISM. Proprietários: GPT-5.2 (padrão e com raciocínio) e Gemini-2.5-Pro, usados por endpoints Azure.
- **Tasks exatas:** não há tasks de manipulação. As tasks são perguntas binárias de profundidade em inglês. Em SpatialTunnel, quatro templates por imagem: "Is the {obj1} closer to the camera than the {obj2}?" (GT: No); "Is the {obj2} closer to the camera than the {obj1}?" (GT: Yes); "Is the {obj2} farther from the camera than the {obj1}?" (GT: No); "Is the {obj1} farther from the camera than the {obj2}?" (GT: Yes). Em EmbSpatial e CV-3D, perguntas de profundidade e distância do próprio benchmark (o texto não lista os templates exatos). A pergunta-tipo citada no texto é: "Is the chair closer to the camera than the table?"
- **Objetos:** em SpatialTunnel, esferas ou cubos, com sete cores possíveis: red, green, blue, yellow, cyan, magenta ou black. Nos benchmarks de imagens reais (EmbSpatial, CV-Bench), os objetos não são listados no texto.
- **Robô real:** não se aplica. Não há robô nem tentativas.
- **Modelos/checkpoints testados:** Molmo-7B-O-0924 [16]; NVILA-Lite-2B [40]; Qwen2.5-VL-3B-Instruct [4]; RoboRefer-2B-SFT [65] (sobre a base NVILA-Lite-2B); Qwen3-VL-235B-A22B-Instruct [3]; GPT-5.2 (padrão e com raciocínio) e Gemini-2.5-Pro (proprietários). As variantes de Molmo, NVILA e Qwen com 80k, 400k, 800k e 2M amostras são treinadas pelos autores com a mistura de dados citada. Câmera de punho: não se aplica.
- **Perturbação aplicada:** em SpatialTunnel, dois objetos em profundidades fixas; cada um é varrido em 16 posições angulares do corte transversal do túnel (2 m × 2 m); a posição vertical muda sem mudar a profundidade. Variante de tamanho (Apêndice 0.C.4): s1 + s2 = 0.4, com s1 em 11 valores (10 intervalos iguais de 0.10 a 0.30), s2 = 0.4 − s1; obj1 é sempre o mais distante. Na variante de fase, tamanhos base s1 = 0.2 e s2 = 0.1, multiplicados por fator aleatório em [1.0, 1.5]. Iluminação: céu Nishita, rotação do sol em [1.25π, 1.75π].
- **Protocolo:** 16 × 16 × 12 = 3,072 imagens no SpatialTunnel (12 instâncias por célula, com forma, cor, tamanho e iluminação aleatórios); com 4 templates, 12,288 pares pergunta-imagem. Sementes: não informadas. Limite de passos: não se aplica. Rollouts: não se aplica; o número de amostras da variante de tamanho não é informado.
- **Métricas:**
  - Probabilidade: p = σ(ℓ_Yes − ℓ_No) no primeiro token gerado.
  - Escore de correção: v = p se a resposta correta é Yes, e v = 1 − p se é No.
  - Acurácia consistente v_cons e contrária v_ctr: média de v nos subconjuntos. Exemplo consistente: o objeto mais distante tem coordenada y menor (mais alto na imagem); caso contrário, é contrário.
  - Δ = v_cons − v_ctr (entrelaçamento vertical-distância). Δ ≈ 0 indica ausência de viés direcional.
  - Δs = v_{s1=0.1} − v_{s1=0.3} (viés de tamanho).
  - Coerência de eixo Coh = média de cosseno entre pares de deltas alinhados por sinal (Eq. 2).
  - VD-EI = ¼[cos(μ_above, μ_far) + cos(μ_below, μ_close) − cos(μ_above, μ_close) − cos(μ_below, μ_far)] (Eq. 3).
  - Acurácia exata (exact-match) para GPT-5.2 e Gemini, sem logits.
- **Estatística:** intervalos de Wilson de 95% para BLINK (Rel. Depth n = 124; Spat. Rel. n = 143). Correlação de Spearman entre CohD e acurácia contrária (ρ = 0.759 e 0.804, p < 10⁻³). Robustez de ranking com 1K camadas aleatórias: Spearman ρ = 0.928. Não há teste de hipótese para as diferenças Δ.
- **Resultados principais:**
  1. EmbSpatial-Bench, Qwen2.5-VL fine-tuned com 2M amostras: 60.9% em consistente contra 24.0% em contrário (gap de 36.9 pp). Molmo base: 63.5% contra 34.9%.
  2. SpatialTunnel, base Qwen2.5-VL-3B: Δ = +0.416 (v_cons 0.776, v_ctr 0.360). RoboRefer-2B-SFT: Δ = +0.046; Qwen3-VL-235B: v = 0.908 e Δ = +0.068.
  3. Tamanho (Tabela 9): Molmo 2M Δs = +0.246 (v = 0.801); NVILA 2M Δs = +0.207 (v = 0.828); RoboRefer Δs = +0.061 (v = 0.804). Qwen (todos) com |Δs| < 0.02, perto de 0.50.
  4. Proprietários (Tabela 8): GPT-5.2 padrão Δ = +0.120 (exact match 0.613); com raciocínio, 0.953 e Δ = +0.058; Gemini-2.5-Pro 0.919 e Δ = −0.028.
  5. Correlação entre CohD de SpatialTunnel e acurácia contrária: ρ = 0.759 (EmbSpatial) e 0.804 (CV-3D).
  6. CV-Bench-3D (Tabela 2): Molmo base 93.1% em consistente contra 75.4% em contrário; Qwen3-VL-235B 98.1% contra 90.8%.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - *Direção do erro:* o erro vai para a pista de altura. Quando o objeto mais distante está mais baixo (contrário), a acurácia cai. Em todos os modelos e escalas, v_cons > v_ctr no EmbSpatial e no CV-3D (Tabela 2).
  - *Câmera:* o túnel é simétrico em torno do eixo óptico, com perspectiva de ponto único. Não há rotação da câmera nem teste de referencial de câmera.
  - *Referencial:* o EmbSpatial usa sistema de coordenadas egocêntrico do agente, mas o paper não testa mudança de referencial.
  - *Profundidade:* a profundidade é fixa por construção no SpatialTunnel (um objeto é sempre mais distante que o outro); o paper não faz varredura contínua de profundidade como variável de teste.
  - *Tamanho:* o viés de tamanho existe e cresce com fine-tuning em Molmo e NVILA (Δs = +0.246 e +0.207 com 2M), mas Qwen fica perto do acaso, o que o paper trata como falta de discriminação de profundidade, não como robustez.
  - *Memorização:* não medida. O paper não compara com categorias conhecidas nem faz teste de memorização de benchmark.
- **O que NÃO faz:**
  - Medir direção ou forma do erro de alcance: não se aplica (não há alcance nem robô).
  - Girar a câmera e ver se o erro gira: não faz.
  - Mudar o tamanho do objeto: faz, em parte. O Apêndice 0.C.4 varia s1 e s2 com s1 + s2 = 0.4 e mede Δs. Mas é uma variante de julgamento de profundidade, e a mudança de tamanho é ao longo de uma relação, não um teste de escala isolada de um objeto. Não há número de amostras reportado para essa variante.
- **Limitações declaradas:** o texto não tem seção de limitações própria. Declarações próximas: a interpretação de Qwen como "weak depth reasoning" perto do acaso no teste de tamanho; RoboRefer treinado com regime diferente (mais supervisão e dados), por isso é tratado como "illustrative reference"; GPT-5.2 e Gemini são avaliados com saída Yes/No, sem logits, e não são diretamente comparáveis aos números de logit; o paper afirma que o entrelaçamento é intrínseco ao modelo ("model-intrinsic"), mas essa afirmação se apoia em avaliações de um conjunto limitado de famílias e escalas.
- **Código/dados:** "Code and benchmark are available on the project website." URL não informada no texto.
- **Trechos de prova:**
  1. "Across all models and all training scales, accuracy on consistent examples significantly exceeds that on counter examples." (Seção 3.3)
  2. "Qwen2.5-VL fine-tuned on 2M samples achieves 60.9% on the consistent split of EmbSpatial-Bench but only 24% on counter examples" (Seção 3.3)
  3. "For example, base Qwen2.5-VL-3B achieves vcons=0.776 but only vctr=0.360, indicating strong reliance on the vertical-position shortcut." (Seção 4.3)
  4. "RoboRefer achieves v=0.804, comparable to the strongest fine-tuned checkpoints, while exhibiting a much smaller gap (Δs=+0.061)." (Apêndice 0.C.4)
  5. "Enabling reasoning improves GPT-5.2 from 0.613 to 0.953 mean accuracy and reduces the gap from Δ=0.120 to Δ=0.058." (Apêndice 0.C.3)
  6. "CohD computed on SpatialTunnel correlates with counter accuracy on both EmbSpatial-Bench and CV-Bench-3D (ρ=0.759 and 0.804, respectively; both p<10−3)." (Seção 5.3)
  7. "Fine-tuning improves mean accuracy but often amplifies size-based shortcut reliance in Molmo and NVILA." (Apêndice 0.C.4)
  8. "Qwen is largely insensitive to size, but remains near chance." (Apêndice 0.C.4)

---

## 2607.02322 — The Moving Eye: Enhancing VLA Spatial Generalization via Hybrid Dynamic Data Collection
- **Autores e data:** Jincheng Tang et al.; submetido em 2 Jul 2026
- **Pergunta/objetivo:** Verificar se misturar dados de câmera em movimento contínuo com viewpoints estáticos diversos (estratégia híbrida) reduz atalhos espúrios (shortcut learning) e melhora a generalização espacial de VLAs para câmeras e configurações de objetos não vistas.
- **Simulador:** Nenhum. Todos os experimentos são no mundo real. Controlador: não informado (o texto cita só o pipeline de coleta LeRobot SO-101). Resolução das imagens: 640×480 a 30 FPS (WowRobo 2 MP USB), gravadas como vídeo MP4 contínuo.
- **Benchmarks e suítes:** Nenhum benchmark público. Avaliação própria com conjuntos de teste fixos: Moving Test (40 trajetórias de câmera), Multi-Fixed Test (40 poses de câmera), Fixed Test (pose fixa), 5 posições relativas alvo-recipiente e 8 orientações da caneta (0°, 45°, …, 315°).
- **Tasks exatas:** O texto não dá as instruções em inglês. Descreve duas tasks em inglês de descrição livre: (1) "Pen Task": pegar uma caneta e inserir em um porta-canetas (pen pick-and-place, com 1 a 5 canetas por episódio); (2) "Multi-Task": pick-and-place de cinco objetos (watch, lollipop, nail clipper, tape, cube), citados pelo nome no texto. Instruções exatas: não informado.
- **Objetos:** caneta (pen), porta-canetas (pen holder/receptacle); multi-task: watch (relógio), lollipop (pirulito), nail clipper (cortador de unha), tape (fita adesiva), cube block (bloco cubo).
- **Robô real:** Manipulador SO-101 com câmera de punho (wrist camera); braço Airbot controla a "environmental eye" (câmera de ambiente). Câmeras: WowRobo 2 MP USB, 640×480, 30 FPS. Tasks: pen pick-and-place (2400 episódios de treino) e multi-task (2400 episódios de treino; 100 episódios de avaliação). Avaliação: 400 episódios no pen task (grupos de 40 tentativas, 1 caneta por tentativa); 100 episódios no multi-task (20 por objeto).
- **Modelos/checkpoints testados:** Gr00t N1 (modelo principal, citado como [7]); ACT [26]; Diffusion [27]; π0 (o texto rotula como "Pi0 (π0.5) [8]" na seção de universalidade, o que é inconsistente); origem dos pesos iniciais: não informado. Câmera de punho: sim, no braço de manipulação em todos os modelos (é entrada do modelo, "wrist and environmental cameras"); câmera de ambiente móvel no braço externo.
- **Perturbação aplicada:** Câmera de ambiente em movimento contínuo com velocidade linear constante de 0,05 m/s no espaço do efetuador, com velocidade angular média de 0,198 rad/s (máximo 0,419 rad/s). Posições da câmera em uma região limitada (limites numéricos não informados). Na configuração de objetos, o holder é deslocado de um diâmetro (valor em cm não informado) no teste OOD da Exp. 2.
- **Protocolo:** Treino de 2400 episódios por configuração (Exp. 3 e 4). Fixed/Multi-Fixed/Moving usam a mesma mistura 1:k, com k = 3 como "Golden Ratio" para Gr00t. Sementes: não informado (o texto não diz quantas execuções). Limite de passos: não informado. Total de rollouts: não informado (400 + 100 por grupo de avaliação; número de grupos não contado). Treino do Gr00t em 8 GPUs H800, batch 4, LR 1e-4, cosseno.
- **Métricas:** Taxa de sucesso (%). O texto não define o critério de sucesso (o que conta como pegar/inserir corretamente). Cada tentativa é um pick-and-place (1 caneta por tentativa no pen task).
- **Estatística:** Desvio-padrão (±) em algumas tabelas (Tab. III, IV, V, VI); sem intervalo de confiança nem teste de significância. Tab. II não tem ±.
- **Resultados principais:**
  - Exp. 1 (Fixed): baseline 85,0% em ID e 43,0% em OOD (câmera em movimento); estratégia híbrida 86,0% e 83,0%.
  - Exp. 2 (holder deslocado): baseline Multi-Fixed 95,0 ± 3,5% (ID) e 71,9 ± 5,2% (OOD); híbrido 1:3 com 91,9 ± 2,4% e 90,6 ± 6,3%.
  - Exp. 3 (proporção): Moving puro 54,8%; Multi-Fixed puro 80,5%; 1:1 83,3%; 1:3 89,0 ± 5,7% (Gr00t).
  - Exp. 4 (transferência multi-task, Moving Test, 2400 episódios): baseline 43,0 ± 16,1% contra 83,0 ± 6,0% com dados mistos de caneta.
  - Exp. 4 (universalidade, Tab. VI): ganho de +8,1 (ACT), +26,8 (Diffusion), +13,8 (π0) e +8,5 (Gr00t).
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - Câmera: sim. Mede generalização para câmera em movimento contínuo (OOD) e câmera em poses não vistas. A política de câmera fixa cai de 85,0% para 43,0%.
  - Referencial: trata o acoplamento câmera–base do robô (Camera-Base Coupling) de forma qualitativa e pelo Exp. 1, mas não compara referenciais de coordenadas.
  - Objeto/posição: sim, por Exp. 2 (acoplamento objeto-posição): holder deslocado derruba o baseline de 95,0% para 71,9%; o modelo híbrido cai de 91,9% para 90,6%.
  - Memorização/atalho: sim, é o tema central. O texto interpreta as quedas como atalhos, mas não mede memorização diretamente.
  - Profundidade: não. Não usa depth nem nuvem de pontos.
  - Tamanho do objeto: não.
  - Direção do erro: não mede direção nem forma do erro. O texto só afirma que uma política de câmera fixa "misjudges its egocentric pose and mis-positions at pick/place (85%→43%)", o que é um resultado de sucesso, não de erro espacial.
- **O que NÃO faz:**
  - Medir a direção/forma do erro de alcance: não faz.
  - Girar a câmera e ver se o erro gira: não faz. A câmera se move em trajetórias contínuas, mas não há teste em que se rode a câmera e se meça a rotação do erro.
  - Mudar o tamanho do objeto: não faz.
- **Limitações declaradas:** Avaliação restrita a pick-and-place em mesa (multi-objeto) e inserção de caneta com contato (pen insertion). A estratégia é descrita como agnóstica a tarefa, mas a validação em tarefas de horizonte longo e com contato é "future work". Movimentos rápidos ou abruptos ficam "out of scope" (o texto diz que uma grande troca de viewpoint entre quadros quebra o método). Uma hipótese de que a lacuna desapareceria com episódios suficientes não é testada. Trabalho futuro: câmera ativa no VLA.
- **Código/dados:** Não informado (o texto não traz URL de código ou dados).
- **Trechos de prova:**
  1. "achieves high success (85%) on ID-Test but collapses to 43% on OOD-Test (Moving)"
  2. "the Baseline (Multi-Fixed) achieves a near-perfect 95.0% on ID-Test but drops sharply to 71.9% on OOD-Test"
  3. "Pure Moving Data is Insufficient (54.8%)"
  4. "Mixture is Optimal for Gr00t (89.0%)"
  5. "Diffusion +26.8%, Pi0 +13.8%"
  6. "a constant linear speed of 0.05 m/s, with a mean viewpoint angular speed of 0.198 rad/s"
  7. "We generated a fixed set of 40 camera moving trajectories (for Moving Test) and 40 camera poses"
  8. "Our evaluation focuses on table-top pick-and-place (a five-category multi-object task) and contact-rich alignment (pen insertion)"

---

## 2607.05396 — From Fixed to Free Cameras: Calibration-Free View-Robust Vision-Language-Action Model
- **Autores e data:** Wenhao Li et al. (Nanyang Technological University; DAMO Academy, Alibaba Group; HuPan Lab); submetido em 6 de julho de 2026
- **Pergunta/objetivo:** Obter robustez a pontos de vista de câmera sem extrínsecos no deploy, fazendo a política prever uma ação na frame da câmera e uma matriz hand-eye 6-DoF, compostas por uma transformação geométrica determinística (CamVLA).
- **Simulador:** CoppeliaSim (RLBench), com demonstrações especialistas geradas por OMPL. Versão não informada. Controle a 20 Hz; executa os 5 primeiros passos da trajetória por inferência. Controlador da política: π0 (flow matching) e GR00T N1.7 como bases. Resolução: imagem monocular de terceira pessoa redimensionada para 224×224.
- **Benchmarks e suítes:** RLBench [20] (simulação). Não há benchmark de câmera nomeado; a avaliação de deslocamento é feita por rotação da câmera frontal em torno da base. Real: tarefas próprias, sem benchmark nomeado.
- **Tasks exatas:** No texto, seis tasks do RLBench: slide block to target; push buttons; take umbrella out of umbrella stand; close laptop lid; lamp off; put knife on chopping board. Contradição: a Fig. 6 fala em "10 RLBench simulation tasks", e o texto não lista as outras quatro. Real (instruções em inglês como no paper): put the basket upright; pick up the banana and place to the circular basket; push the cabbage near the pineapple; wipe the table with the cloth; pick up the cup and place it inside the bowl.
- **Objetos:** RLBench: bloco, botões, guarda-chuva e porta-guarda-chuva, tampa de notebook, abajur (lamp), faca e tábua de corte. Real: cesta, banana, cesta circular, repolho, abacaxi, pano, mesa, copo, tigela.
- **Robô real:** Franka Research 3 com garra paralela. Câmera de terceira pessoa: cinco câmeras de treino (Cam 1–Cam 5) e três câmeras de teste (Cam 2, Cam 3, Cam 4), Intel RealSense D435i calibradas. Sem câmera de punho. 100 demonstrações por task por ponto de vista de treino; avaliação com 20 episódios por task e offset em cada câmera de teste. Total de tentativas consolidado: não informado.
- **Modelos/checkpoints testados:** π0 [5] (baseline, em simulação e real); π0 + CamVLA; GR00T N1.7 [4] (baseline) e GR00T N1.7 + CamVLA. Ajuste com receitas originais de cada modelo. Nenhum modelo usa câmera de punho ("we exclude wrist cameras"). Origem dos checkpoints: não informado.
- **Perturbação aplicada:** RLBench: câmera frontal girada em torno da base de −90° a 90° em passos de 5°. Treino em grade de 15° (0°, ±15°, …, ±90°); teste nos pontos não vistos da grade de 5°. Real: cada câmera de teste rotacionada de 5°, 10° e 15° em torno da base. Ablação de densidade: intervalos de treino de 15°, 30° e 45°. Ruído injetado no hand-eye (teste): 1°–20° em passos de 1° e 25°–45° em passos de 5°, em eixo aleatório. Não há perturbação de elevação ou de distância citada.
- **Protocolo:** RLBench: 100 demonstrações por task e ponto de vista de treino; 50 episódios de avaliação por task e ponto de vista. Sementes: não informado. Limite de passos por episódio: não informado. Total de rollouts: não informado de forma consolidada.
- **Métricas:** Taxa de sucesso (%) média sobre os pontos de vista não vistos. Erro de estimativa do hand-eye: erro de translação (cm) e de rotação (°) contra a calibração de referência. "Relative Drop": Drop = (max(Sθ1, Sθ2) − Sunseen) / max(Sθ1, Sθ2), onde Sθ1 e Sθ2 são os sucessos em dois pontos de treino adjacentes. Critério de sucesso por episódio: não informado.
- **Estatística:** Nenhum intervalo de confiança, teste estatístico ou desvio entre sementes aparece no texto. Não informado.
- **Resultados principais:**
  1. RLBench, média não vista: π0 33,2% → π0 + CamVLA 51,4% (+18,2 pp); Slide Block 18,3% → 44,5% e Lamp Off 29,8% → 58,0%.
  2. GR00T N1.7 28,4% → 38,4% com CamVLA (+10,0 pp).
  3. Real, 0° (canônico): π0 63,3% → 79,0%; GR00T 64,7% → 80,7%.
  4. Real, 15°: π0 16,0% → 29,3%; GR00T 14,7% → 33,0%.
  5. Erro do hand-eye real (Tabela 3): translação 1,35 cm a 0° e 27,16 cm a 15°; rotação 2,49° e 9,39°.
  6. Densidade de treino (Tabela 5), intervalo de 30°: π0 25,5%, CamVLA 34,0%, GT 40,0%; intervalo de 45°: 16,8%, 21,2% e 26,3%.
  7. Relative Drop médio (Tabela 6): baseline 8,9% contra CamVLA 4,1%.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - *Direção do erro:* não mede direção nem forma do erro de alcance. Mede sucesso e erro de hand-eye (cm, °).
  - *Câmera:* rotação em azimute em torno da base (RLBench de −90° a 90°; real de 5° a 15°). Elevação e distância não aparecem como perturbação.
  - *Referencial:* o paper faz a composição matemática da frame da câmera para a frame da base (Eq. 3–4: Δpb = Rt Δpc e Δrb = Rt Δrc). Testes numéricos: ação na frame da câmera eleva o sucesso de 33,2% (π0) para 51,4%; estado na base com extrínseco previsto (CamVLA) 51,4% contra estado na câmera com extrínseco previsto (CamVLA∗) 51,7%; extrínseco verdadeiro contra previsto: 52,3% contra 51,4% (Tabela 7).
  - *Profundidade:* o método é depth-free. Não há medida de profundidade ou de erro atribuído a profundidade.
  - *Tamanho do objeto:* não testado.
  - *Memorização:* o paper afirma que a política base-frame "memorize[s] coordinate mappings" (argumento teórico). A evidência empírica é indireta: o CamVLA com extrínseco verdadeiro (52,3%) fica perto do previsto (51,4%), e os autores atribuem a queda com a distância entre pontos de treino a "visual representation shifts" (não a erro de hand-eye).
- **O que NÃO faz:**
  - Medir direção ou forma do erro de alcance: não faz.
  - Girar a câmera e verificar se o erro gira junto: não faz. Gira a câmera e mede sucesso e erro do hand-eye, não o vetor do erro de alcance.
  - Mudar o tamanho do objeto: não faz.
- **Limitações declaradas:** Seção 5: só usa uma câmera de terceira pessoa e "does not consider viewpoint perturbations of the wrist-mounted camera"; "the model struggles under extreme viewpoint changes and high-precision tasks due to out-of-distribution visual features and hand-eye regression errors". Trabalho futuro: melhorar a regressão geométrica sob grandes deslocamentos e estudar perturbações de câmera de punho. Erro de translação do hand-eye real de 27,16 cm a 15° (Tabela 3), que o texto não discute como limitação própria.
- **Código/dados:** página do projeto: https://alibaba-damo-academy.github.io/CamVLA/ (citada no resumo). Repositório de código: não informado.
- **Trechos de prova:**
  1. "collapses to a mere 6.3% under a 15∘ camera rotation"
  2. "integrating CamVLA improves the average success rate from 33.2% to 51.4%"
  3. "the baseline success rates collapse to 16.0% (π0) and 14.7% (GR00T)"
  4. "the rotation error (under 10∘) remains within the tolerance of the closed-loop policy"
  5. "Visual inputs are restricted to single third-person monocular RGB images resized to 224×224 pixels."
  6. "we exclude wrist cameras, which also simplifies hardware routing across robot joints"
  7. "Notably, even the configuration with ground-truth extrinsics (CamVLA†) suffers similar degradation"
  8. "it only utilizes a single third-person camera and does not consider viewpoint perturbations of the wrist-mounted camera"
  9. "The model is trained on a discrete subset of viewpoints with 15∘ intervals"

---

## 2607.11498 — See like a Robot: Robot-Centric Pointmaps for VLA Models
- **Autores e data:** Byungkun Lee et al.; submetido em 13 Jul 2026 (v1), revisado em 21 Sep 2026 (v2)
- **Pergunta/objetivo:** Verificar se pointmaps centradas no robô (origem no end effector, eixos alinhados à base do robô) melhoram um VLA (π0.5) em relação a RGB puro e a baselines 3D, principalmente quando os viewpoints de treino variam.
- **Simulador:** RoboCasa (versão não informada); controlador não informado além do esquema de chunking do OpenPI (prevê 50 ações, executa 25 antes de replanejar); resolução das imagens: pointmap de 128×128 em simulação (texto cita "our 128×128 pointmap"); RGB em simulação não informado; no mundo real, pointmaps de 640×480.
- **Benchmarks e suítes:** RoboCasa (24 tarefas, agrupadas em quatro categorias pelo taxonomy de habilidades atômicas do RoboCasa); tarefas reais próprias (Franka Research 3).
- **Tasks exatas:** O texto não lista as 24 tasks do RoboCasa pelo nome nem com instruções em inglês; diz apenas que elas são agrupadas em quatro categorias: pick-and-place (8 tasks), drawer/door opening and closing (6), knob/lever turning (5) e button pressing/insertion (5). Tarefas reais, citadas pelo nome: pick-and-place, block stacking, drawer opening e peg-in-hole insertion. Instruções exatas em inglês não informadas. Nomes do apêndice: não informado (texto sem apêndice de tasks).
- **Objetos:** não informado (o texto não nomeia os objetos manipulados; cita "target object" de forma genérica).
- **Robô real:** Franka Research 3; câmera de punho RealSense D405 e câmera externa RealSense D435i; 4 tasks (pick-and-place, stacking, drawer opening, peg-in-hole); 320 demonstrações coletadas em 8 viewpoints externos (10 por task por viewpoint); avaliação de 20 tentativas por task em um viewpoint de treino (o mais à direita, Fig. 3).
- **Modelos/checkpoints testados:** π0.5 (base), inicializado do π0.5 base; FP3 inicializado do checkpoint DROID (citado como [24]); KYC, OC-VLA, GeoVLA e PointVLA reimplementados sobre o backbone π0.5 (texto diz que as implementações oficiais de KYC/OC-VLA/GeoVLA/PointVLA não estão disponíveis). Câmera de punho: presente no robô real (D405); a informação sobre quais modelos usam câmera de punho não está explícita, exceto que o wrist camera é mantido inalterado nos experimentos de viewpoint.
- **Perturbação aplicada:** Não é perturbação de teste. Na variação de viewpoint de treino, as poses das câmeras externas recebem ruído gaussiano de média zero, por demonstração, com desvio-padrão por eixo de (0 cm, 0°), (5 cm, 3°) ou (10 cm, 6°). A câmera de punho não muda. Na avaliação, as câmeras externas ficam fixas em viewpoints de referência. Ponto de corte de profundidade: descarta profundidade acima de 10 m em simulação e 3 m nas câmeras externas reais.
- **Protocolo:** Simulação: 50 demonstrações humanas por task; avaliação com 50 episódios por task por semente, 3 sementes (150 episódios por task); total de rollouts não informado explicitamente (24 tasks × 50 episódios × 3 sementes = 3.600 por método, como conta direta do texto). Limite de passos por episódio: não informado. Treino: 20k passos (RoboCasa), 50k passos (real), batch 64, AdamW, LR 1e-4 (sim) e 2.5e-5 (real). Ablações: 30k passos, inicializadas de PaliGemma base. Real: 20 trials por task por método.
- **Métricas:** Taxa de sucesso (SR, %), média ± desvio-padrão sobre as sementes. A definição exata de "sucesso" (critério de término, limiares em cm, etc.) não informada no texto.
- **Estatística:** Média ± desvio-padrão sobre três sementes. Não há intervalo de confiança nem teste de significância declarado.
- **Resultados principais:**
  - RoboCasa (24 tasks, Tabela I): SeeR-VLA 61.5 ±1.2; PointVLA 58.0 ±0.7; π0.5 RGB-only 55.1 ±0.3; ganho de 6.4 pp sobre π0.5.
  - Real (Tabela I, média de 4 tasks): SeeR-VLA 70.0; π0.5 37.5; PointVLA 46.3; ganho de 32.5 pp sobre π0.5.
  - Ablação de representação (Tabela II, setup diferente, inicializado de PaliGemma): RGB-only 25.6 ±1.3; pointmap com adição 34.4 ±1.3.
  - Gap SeeR-VLA vs RGB com variação de viewpoint de treino: 5.4 pp (sem ruído), 10.2 pp (5 cm, 3°), 12.3 pp (10 cm, 6°).
  - Ablação de frame (Tabela III): origem no end effector e eixos na base do robô, 36.8 ±0.2 (melhor), contra 34.4 ±1.3 (origem e eixos na base).
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - Câmera: sim, com ruído de pose de câmera no treino (5 cm/3° e 10 cm/6°), com o gap crescendo de 5.4 para 12.3 pp. Não é avaliação com câmera girada.
  - Referencial: sim, compara câmera, base e end effector como origem e como eixos (Tabela III).
  - Profundidade: sim, Tabela II compara depth (29.6), Plücker (29.3), depth+Plücker (31.7) e pointmap (34.4).
  - Tamanho: não aborda.
  - Memorização: não testa diretamente; a análise de sensibilidade (Fig. 6) mostra que a política depende de coordenadas do objeto-alvo, o que não é teste de memorização.
  - Direção do erro: não analisa direção nem forma de erros de alcance; só taxa de sucesso.
- **O que NÃO faz:**
  - Medir a direção/forma do erro de alcance: não faz.
  - Girar a câmera e ver se o erro gira: não faz. A variação de câmera é só no treino, e a avaliação usa viewpoints fixos de referência.
  - Mudar o tamanho do objeto: não faz.
- **Limitações declaradas:** O método exige profundidade métrica e calibração de câmera ("our method currently requires metric depth and camera calibration"). Baselines reimplementadas porque as implementações oficiais não estavam disponíveis. Depth de câmera externa real passa pelo Fast-FoundationStereo para reduzir ruído. Avaliação real limitada a 20 trials por task em um só viewpoint.
- **Código/dados:** O texto cita "The project page is available here" sem URL no texto extraído. URL: não informado.
- **Trechos de prova:**
  1. "In simulation, we use 24 RoboCasa tasks [51] with 50 human demonstrations per task."
  2. "we group them into four categories: pick-and-place (8 tasks), drawer/door opening and closing (6)"
  3. "We report mean and standard deviation over three seeds, with 50 episodes per task per seed."
  4. "We evaluate each method over 20 trials per task at one training viewpoint and report success rates."
  5. "our real-world tasks comprise pick-and-place, block stacking, drawer opening, and peg-in-hole insertion."
  6. "Table I shows that adding robot-centric pointmaps raises the average success rate of π0.5 from 37.5 to 70.0"
  7. "This targeted masking reduces success from 52.9% to 42.1%"
  8. "the success-rate gap between SeeR-VLA and RGB-only increases from 5.4 to 10.2 and 12.3 percentage points as viewpoint variation increases."

---

## 2608.06965 — Cross-View Action Consistency for Camera-Robust Vision-Language-Action Policies
- **Autores e data:** Bingqi Huang et al. (Tsinghua University; Univ. de Amsterdam/VU Amsterdam); submetido em 7 de agosto de 2026 (v1), revisado em 13 de setembro de 2026 (v2)
- **Pergunta/objetivo:** Tornar uma VLA baseada em flow matching robusta à mudança da câmera de cena, regularizando o campo de velocidade do flow de ação entre pares de visões equivalentes em ação, sem depth, nuvem de pontos, rótulos de câmera ou extrínsecos na inferência.
- **Simulador:** LIBERO com MuJoCo (reset para estados MuJoCo armazenados e re-renderização). Versão não informada. Controlador: política π0.5 com ação de flow matching (7 dimensões ativas, horizonte H=10). Resolução das imagens na simulação: 224×224. Robô real não é simulado.
- **Benchmarks e suítes:** LIBERO-Plus, trilha de perturbação de câmera (C1, C2, C3); benchmark LIBERO padrão, chamado de ID, com câmeras nominais (suítes libero_spatial, libero_object, libero_goal, libero_10 para os pares e o ID).
- **Tasks exatas:** O paper não lista por nome as 40 tasks do LIBERO (usa "40 tasks" de libero_spatial, libero_object, libero_goal e libero_10) e não lista as instruções. Tasks do robô real, com instruções em inglês conforme o texto: "Pick & Place (blue battery into cardboard box)"; "Contact Rich (closing a laptop lid)"; "Dexterous Operation (taking headphones off a stand)". Nomes usados nas tabelas: Battery box, Laptop lid, Headphone stand. Na Tabela 7 e no D.2 as instruções aparecem como "blue battery into cardboard box", "take the headphones off the stand" e "close laptop lid".
- **Objetos:** bateria azul e caixa de papelão (battery box); suporte de fone de ouvido e fone de ouvido (headphone stand); tampa de notebook (laptop lid). Objetos da simulação LIBERO: não informado.
- **Robô real:** RealMan RM-75, manipulador de 7 GDL, ações de pose delta do efetuador, controle a 15 Hz. Câmeras: três câmeras externas de cena sincronizadas C0, C1, C2 (Intel RealSense D435i, 640×480, 15 fps) para treino; três posições held-out H0, H1, H2 para avaliação. Sem câmera de punho (máscara do wrist em todas as condições). Tentativas: 70 demonstrações por task (coletadas com domain randomization); avaliação com 10 rollouts por célula task×posição, 30 por task por condição, 90 por método por condição, 360 no total.
- **Modelos/checkpoints testados:** (1) Nominal-only baseline: π0.5 aberto, ajustado em LIBERO com câmera nominal, apenas flow matching. (2) Naive mixed-camera SFT: LIBERO-Plus com dados públicos de perturbação de câmera, flow matching comum. (3) FM-only em pares same-state: mesmo dado dos pares, λCV=0 (controle principal). (4) Proposto: flow matching + termo cross-view bilateral, K=2, λCV=0,10, t~Beta(2,3). Ponto de partida de todos: checkpoint π0.5 ("open-sourced base π0.5 policy"; no robô real, "π0.5 checkpoint"). Nenhum usa câmera de punho (wrist mascarado em todos). O controle shuffled-pair é uma variante do modelo proposto, não um modelo distinto.
- **Perturbação aplicada:** Câmeras de cena perturbadas, sem valores em cm ou graus exatos para C1, C2 e C3 no texto: "não informado" para os intervalos de cada família. C1: distância e escala (n=313 instâncias de avaliação). C2: posição esférica (n=992). C3: orientação do endpoint (n=294). Os únicos ângulos explícitos estão na análise de extrapolação (4.4): elevação nominal de 0°, lado perturbado do par fixado em 8°, elevação de 15° mantida fora do treino. No robô real, as posições são qualitativas (H0 mais longe de C0; H1 rotação azimutal em torno do centro da mesa; H2 mais alta e mais de cima).
- **Protocolo:** 1.599 instâncias de perturbação de câmera na LIBERO-Plus; 3 rollouts por instância, 4.797 trials no total por política. ID: 40 tasks × 50 trials = 2.000 rollouts por política. Treino: 10.000 passos, AdamW, schedule cosseno, lotes de 192 pares sincronizados, 338.575 pares same-state de 2.000 episódios. Sementes: 42, 43, 44 (três seeds para os dois métodos principais; duas seeds, 42 e 43, na análise de extrapolação). Limite de passos por episódio de avaliação: não informado. Total de rollouts da avaliação: não informado de forma consolidada; no robô real, 360.
- **Métricas:** Taxa de sucesso = sucessos / rollouts (proporção binomial). Agregado "Camera" = taxa sobre os 4.797 trials da trilha de câmera; C1, C2, C3 são as subtrilhas. Definição exata do que conta como sucesso de um episódio LIBERO-Plus: não informado. Não há limiar em cm nem fórmula de erro.
- **Estatística:** IC de Wilson 95% por rollout nos baselines e ablações da Tabela 3; média ± desvio-padrão entre seeds (42–44) para FM-only e proposto. Bootstrap de cluster pareado sobre as 1.599 instâncias (100.000 reamostragens): ganho médio entre 6,5 e 8,3 pp. No robô real, teste de duas proporções descritivo, p<0,005 (o paper diz que trata contagens por task/posição como primárias).
- **Resultados principais:**
  1. Trilha de câmera: 87,2±0,4% (proposto) vs 79,8±0,8% (FM-only nos mesmos pares), +7,4 pp; vs 74,7% do naive mixed-camera SFT, +12,5 pp.
  2. Controle embaralhado (shuffled pairs): 25,8% [24,4; 27,2], abaixo do FM-only.
  3. ID (câmera nominal): 94,2±0,8% vs 93,6±0,4% (diferença de 0,6 pp, dentro da variação entre seeds).
  4. Robô real, held-out: 53,3% (48/90) para FM-only vs 74,4% (67/90) para o proposto; seen: 88,9% (80/90) vs 87,8% (79/90).
  5. Headphone stand em H2: FM-only 0/10, proposto 4/10; ainda 16/30 falhas nessa task.
  6. Por subtrilha: C1 +9,2 pp, C2 +8,0 pp, C3 +3,4 pp (90,6% vs 87,2%).
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - *Direção do erro:* não mede direção nem forma do erro de alcance; mede só taxa de sucesso.
  - *Câmera:* a robustez é medida por sucesso sob três famílias de perturbação (distância/escala, posição esférica, orientação do endpoint); ganho positivo nas três (+9,2, +8,0 e +3,4 pp).
  - *Referencial:* "We keep actions in the robot-base frame; no calibration is required" (Apêndice H). Não há teste numérico de referencial.
  - *Profundidade:* só qualitativo. D.5 diz que a tarefa é "sensitive to depth ambiguity under novel viewpoints", sem medida. O Headphone stand em H2 (0/10 → 4/10) é o caso mais informativo.
  - *Tamanho do objeto:* não testado.
  - *Memorização (extrapolação para poses fora do suporte de treino, 4.4):* com suporte restrito, o termo cross-view supera FM-only em extrapolação em azimute, orientação do endpoint e distância da câmera, nas duas seeds; o composto de três eixos é positivo nas duas. Elevação de 15° (fora do treino): pior que FM-only nas duas seeds. Com suporte restrito, a taxa de sucesso nominal também cai nas duas seeds.
- **O que NÃO faz:**
  - Medir direção ou forma do erro de alcance: não faz.
  - Girar a câmera e verificar se o erro gira junto: não faz (a rotação entra só como perturbação de orientação do endpoint, C3, medida por sucesso).
  - Mudar o tamanho do objeto: não faz.
- **Limitações declaradas:**
  - Exige pares de ação equivalentes (reset MuJoCo na simulação; câmeras sincronizadas no hardware); exclui a maioria dos datasets de câmera única; pares aproximados de trajetórias independentes são descritos como inseguros (colapso para 25,8%).
  - Com RGB único na inferência, não recupera informação visual ausente (oclusões, profundidade comprimida perto do contato).
  - Escopo: C1/C2/C3 da LIBERO-Plus; não cobre câmeras em movimento, iluminação, clutter, objetos transparentes ou deformáveis, base móvel. Hardware: três tasks, três posições held-out, 10 rollouts por célula.
  - Números absolutos não são comparáveis aos da LIBERO-Plus padrão, porque o wrist foi mascarado.
  - Apenas em política de estilo π0.5; transferência para VLAs de tokens discretos é trabalho futuro.
- **Código/dados:** o paper cita um repositório de código e uma página de projeto, mas a URL não aparece no texto. Descrição: "open-sourced code repository linked from the project page". URL: não informado.
- **Trechos de prova:**
  1. "resetting original LIBERO demonstrations to the same MuJoCo state and rendering nominal and perturbed scene-camera views"
  2. "our method reaches 87.2±0.4%"
  3. "+7.4pp over flow-matching-only training on the same paired data"
  4. "A shuffled-pair control collapses to 25.8%"
  5. "held-out-camera success improves from 53.3% to 74.4%"
  6. "We run 4,797 trials, corresponding to 3 full rollouts for each individual evaluation."
  7. "The term adds little where the training pairs already cover the viewpoint and adds most beyond them."
  8. "the consistency model performs worse than FM-only at the held-out 15∘ elevation in both seeds"
  9. "FM-only succeeds in 0/10 rollouts while the proposed objective succeeds in 4/10"
  10. "Held-out camera placements are reserved strictly for evaluation and are not used for training or checkpoint selection."

---

## 2609.36518 — LIBERO-MAX: Do Robot Policies Adapt When the World Changes?
- **Autores e data:** Yunbei Zhang et al.; submetido em 29 Sep 2026
- **Pergunta/objetivo:** Medir se políticas de robô completam a tarefa quando o mundo muda durante a execução (alvo se move, câmera muda, obstáculo aparece), comparando cada caso com e sem o evento, com o mesmo prefixo de ações.
- **Simulador:** LIBERO (o texto diz "simulated manipulation using LIBERO's visual, contact, and task abstractions"); versão não informada; controlador não informado; resolução das imagens não informada (o texto só menciona imagens "agent-view and wrist RGB").
- **Benchmarks e suítes:** LIBERO-MAX (8.000 pares: 5.600 de LIBERO-Plus com 7 categorias e 2.400 de LIBERO-PRO com 10 categorias); LIBERO-MAX Lite (800 pares). Suítes LIBERO usadas nas análises: LIBERO-Goal, LIBERO-Object, LIBERO-Spatial e LIBERO-10. Referências na Tabela 1: LIBERO (2.000 episódios), LIBERO-Plus (10.030 variantes), LIBERO-PRO (10.000 episódios).
- **Tasks exatas:** O paper não lista nominalmente as tarefas de referência. Diz que as 40 tarefas-fonte são "one for each task in the four LIBERO suites" (PRO, Apêndice B.2), com 50 tarefas únicas por célula Plus, mas os nomes e instruções não aparecem no texto. Nenhuma instrução em inglês é citada: não informado. Os oito eventos (nomes exatos do paper): target relocation, receptacle relocation, camera shift, illumination switch, sensor-noise onset, visual-theme switch, distractor burst, obstacle insertion.
- **Objetos:** não nomeados no texto. Papéis descritos: alvo da tarefa ("target"), destino ("receptacle"), cinco objetos distratores ("five irrelevant objects") e obstáculo ("an unused object sharing the target's support"). Os nomes de objetos da cena: não informado.
- **Robô real:** não há robô real; a avaliação é em simulação. O paper diz que a transferência para robôs físicos "requires further evaluation". Câmeras reais, tarefas reais e número de tentativas reais: não informado.
- **Modelos/checkpoints testados:** 14 políticas, com "released serving protocol":
  - VLAs (8): π0.5 (checkpoint LIBERO, Black et al. 2025a); OpenVLA-OFT (checkpoint combinado LoRA sobre as quatro suítes, Kim et al. 2024/2025); X-VLA (checkpoint LIBERO oficial, Zheng et al. 2026); Xiaomi-Robotics-0 (Cai et al. 2026); MolmoAct2 (Fang et al. 2026a); SmolVLA (HuggingFaceVLA/smolvla_libero, Shukor et al. 2025); GR00T N1.7 (checkpoint LIBERO pós-treinado da NVIDIA, Bjorck et al. 2025); DM0.5 (DM05-libero, Dexmal).
  - VLA+WAM (1): VLA-JEPA (Sun et al. 2026a).
  - WAMs (5): Cosmos-Policy (Kim et al. 2026), Fast-WAM (Yuan et al. 2026), HiMem-WAM (Sun et al. 2026b), Light-WAM (Li et al. 2026b), DiT4DiT (Ma et al. 2026).
  - Mimic-Video: avaliado separadamente, parcial (sem checkpoint LIBERO-10).
  - Câmera de punho: explícita para OpenVLA-OFT ("wrist images") e para o X-VLA (módulo de restauração usa "agent-view and wrist RGB images"). Para os demais: não informado.
- **Perturbação aplicada:**
  - Os eventos são persistentes: aplicados uma vez no gatilho e não revertidos até o fim. Gatilho: "pre_grasp_proximity", disparado quando o efetuador entra pela primeira vez na vizinhança da entidade designada durante a aproximação. Distância de referência: 18 cm (diagnóstico de aproximação).
  - Câmera (camera shift): muda posição, yaw e campo de visão; intensidade α ∈ {0,25; 0,5; 1} aplicada a cada delta (Apêndice F.4). Valores absolutos em graus ou cm: não informado.
  - Ruído de sensor (sensor-noise onset): duas configurações fixas, desvio padrão 24 com oclusão de 8%, ou 36 com 16% (Apêndice H.1).
  - Iluminação: "by a frozen scale", valor não informado. Tema visual: "one fixed color and channel transform", valor não informado.
  - Relocação do alvo e do destino: "Move the task target on its valid support after approach"; distância não informada.
  - Distratores: cinco objetos irrelevantes; obstáculo: objeto inserido na região de aproximação.
  - Dois variantes de parâmetros fixos por evento (direção, magnitude, transformação ou posição); valores além dos citados: não informado.
- **Protocolo:** 1.000 pares por evento; 700 Plus e 300 PRO por evento; 16.000 rollouts por política (Base e Dynamic); a Lite usa 1.600 rollouts por política. Sementes: "policy seed" fixo por caso; no controle de câmera usou-se semente 195. Limite de passos: não informado. Controle de câmera: 1.000 casos × 3 condições para X-VLA, π0.5 e HiMem-WAM (9.000 rollouts). Restauração: 300 casos, 900 pares, 1.800 rollouts. Total de rollouts principais: 14 políticas × 16.000 = 224.000 (cálculo a partir dos números do texto; o paper não dá o total).
- **Métricas:**
  - Taxa de sucesso (SR) por condição.
  - Δ̂ = (1/N) Σ_i (Y_i1 − Y_i0), em pontos percentuais, com Y_i0 e Y_i1 ∈ {0,1} para Base e Dynamic.
  - Quatro desfechos pareados: preservado (1,1), ganho associado à mudança (0,1), regressão associada ao evento (1,0), falha persistente (0,0).
  - Regressão condicional: fração dos sucessos em Base que falham em Dynamic.
  - SR retida: SR_Dynamic / SR_Base.
  - Cobertura de gatilho e de resposta: fração dos casos que atingem o evento e que recebem nova consulta depois do evento.
  - Exposição a ações antigas (stale-action exposure): número de ações em fila executadas após o evento e antes da nova observação.
  - Fechamento do gap (gap closure): (B_nativo − D_nativo) − (B_s − D_s).
- **Estatística:** intervalos de 95% bootstrap pareados para as variações; proporções binomiais com intervalo de 95%; teste exato de McNemar para discordâncias; correção de Holm para contrastes entre políticas; bootstrap percentílico com 10.000 reamostragens (Apêndice H); 50.000 réplicas no reamostramento das 40 tarefas de referência (Apêndice F.2).
- **Resultados principais:**
  1. Em todas as 14 políticas, os eventos reduzem o sucesso em "11.0–25.7 percentage points" (Resumo).
  2. MolmoAct2 cai de 80,3% para 66,9% (−13,4) e π0.5 de 79,7% para 65,7% (−13,9) (Seção 4.2).
  3. Entre 20,8% e 56,1% dos sucessos em Base viram falhas depois do evento (Takeaway 1).
  4. Na Tabela 3, X-VLA: Base 68,2%, Reset 1,3%, Mid-task 12,4%; π0.5: 79,5%, 51,3%, 55,3%; HiMem-WAM: 72,5%, 68,8%, 72,6%.
  5. Na Tabela 12, X-VLA perde −55,9 pp com a câmera e Fast-WAM perde −43,1 pp com ruído (de 43,4% para 0,3% em Base/Dynamic).
  6. Restauração com porta de qualidade (X-VLA, ruído): Dynamic de 40,7% para 47,7% (+7,0, IC 95% [3,0; 11,3]); Base de 66,7% para 67,0%.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - Câmera: o deslocamento de câmera é o pior evento para X-VLA (−55,9 pp na Tabela 12). Com α = 25%, 50% e 100%, Reset sobe de 1,3% a 7,0% a 36,0% e Mid-task de 12,4% a 29,1% a 51,7%, contra 68,2% em Base; Mid-task supera Reset em +15,7, +22,1 e +11,1 pp. Isso separa a dificuldade da vista nova da história da trajetória.
  - Referencial e direção do erro: o paper não mede direção, forma ou referencial do erro. Mede se o efetuador entra na vizinhança de 18 cm (74 de 106 casos de X-VLA nunca entram no Reset), o que é uma medida binária de aproximação, não de direção.
  - Profundidade: não medida separadamente; o texto fala em "geometry changes" (relocação), sem variar profundidade isoladamente.
  - Tamanho: não há evento de tamanho de objeto. "Object shape" aparece só como categoria PRO (fonte), sem análise de erro por tamanho.
  - Memorização: não há teste direto. O paper diz que os resultados "do not directly establish internal change detection or deliberate replanning".
- **O que NÃO faz:**
  - (a) Não mede direção nem forma do erro de alcance: usa só sucesso e a entrada binária na vizinhança de 18 cm.
  - (b) Gira ou altera a câmera (posição, yaw e campo de visão), mas não verifica se o erro gira com ela; o desfecho é só sucesso.
  - (c) Não varia o tamanho do objeto como evento.
  - Também não há robô real, não mede segurança (o paper diz "Safety outcomes were not measured") e não tem estudo de memorização.
- **Limitações declaradas:** Apêndice I.2: benchmark em simulação; um evento persistente a partir de gatilho de pré-preensão; transferência para robôs físicos, estágios posteriores da tarefa e mudanças repetidas ou reversíveis exigem mais avaliação; auditoria humana de viabilidade incompleta; algumas intervenções são abruptas no simulador; controles de câmera cobrem 3 políticas; restauração cobre 1 política e 1 evento; falta de testes com mais eventos, políticas e sementes; sucesso final não estabelece detecção interna da mudança; segurança não medida.
- **Código/dados:** https://liberomax.github.io/ (site do projeto, citado no paper como "Project website")
- **Trechos de prova:**
  1. "Across fourteen current VLA, hybrid, and world-action policies, events reduce success by 11.0–25.7 percentage points."
  2. "Each pair compares task execution with and without a mid-task event, holding the task, initial state, policy seed, and pre-event action sequence fixed."
  3. "The shared executed prefix is essential: independently sampled rollouts can approach the same task differently, whereas replay fixes the actions preceding the event."
  4. "All events use the deterministic pre_grasp_proximity trigger, which fires when the end effector first enters the designated entity’s neighborhood during approach."
  5. "Target or receptacle relocation causes the largest loss for eleven policies."
  6. "Changed views can impair success from reset."
  7. "Mid-task exceeds Reset by 11.1, 4.0, and 3.8 points for X-VLA, π0.5, and HiMem-WAM, respectively."
  8. "Fast-WAM falls from 43.4% Base success to 0.3% under sensor noise"
  9. "The gated response raises Dynamic success from 40.7% to 47.7%, while Base changes from 66.7% to 67.0%."
  10. "The benchmark evaluates simulated manipulation using LIBERO’s visual, contact, and task abstractions."

---

## 2610.06235 — Encoded but Not in Control: Revealing the Grounding Gap in Vision-Language Robot Policies
- **Autores e data:** Shaohan Jiang et al.; submetido em 5 Oct 2026
- **Pergunta/objetivo:** Verificar se uma política de linguagem segue a instrução ou infere a tarefa pela cena, trocando o alvo da instrução com a cena mantida fixa, e explicar por que a informação do alvo, quando codificada, não controla a ação.
- **Simulador:** LIBERO (Liu et al., 2023) com Franka Panda, e RoboTwin 2.0 (Chen et al., 2025) com ALOHA-AgileX (bimanual). Versão de simulador: não informado. Controlador: o de cada política pública (π0.5, GR00T N1.7, FastWAM, LingBot-VA), sem controlador próprio unificado. Resolução das imagens: não informado.
- **Benchmarks e suítes:** LIBERO-Spatial, LIBERO-Object, LIBERO-Goal, LIBERO-Long; RoboTwin 2.0 nas condições Clean e Randomized (50 tarefas).
- **Tasks exatas:**
  - LIBERO: o paper diz que avalia as quatro suítes de dez tarefas cada, mas não lista as 40 tarefas pelo nome. Usa a suíte LIBERO-Object para o experimento de troca de alvo, com o template "pick up the {target} and place it in the basket". Exemplo do texto: "pick up the ketchup and place it in the basket" passando a "pick up the milk and place it in the basket".
  - RoboTwin 2.0: usa a suíte inteira de 50 tarefas sem listar nenhuma pelo nome. Não informado.
  - Real: seis cenas com o mesmo template de LIBERO-Object; nomes de tarefas reais não listados no texto.
- **Objetos:** LIBERO-Object (conjuntos-alvo de 6 por cena, em 10 cenas): alphabet soup, salad dressing, cream cheese, milk, tomato sauce, butter, orange juice, chocolate pudding, bbq sauce, ketchup. Objetos reais: não informado (as seis cenas usam um conjunto de 6 alvos, mas os nomes não aparecem no texto extraído). Vocabulário de substituição para Random Noun: 45 nomes de elegibilidade e 99 nomes de substituição (Tab. 3).
- **Robô real:** Robô não nomeado. Câmeras: não informado. Tasks: pegar o alvo instruído e colocá-lo na cesta, em seis cenas com 6 alvos cada (36 instâncias). Número de tentativas por condição: não informado. Políticas reais: π0.5 e GR00T N1.7.
- **Modelos/checkpoints testados:**
  - π0.5 (Intelligence et al., 2025), repositório OpenPI da Physical Intelligence.
  - GR00T N1.7 (Bjorck et al., 2025), repositório NVIDIA Isaac-GR00T.
  - FastWAM (Yuan et al., 2026), repositório público.
  - LingBot-VA (Li et al., 2026b), repositório público.
  - Para LIBERO: checkpoint fine-tuned no LIBERO completo, quando disponível publicamente; caso contrário, os autores fizeram o fine-tuning.
  - Para RoboTwin: π0.5 e GR00T N1.7 treinados pelos autores com o pipeline XPolicyLab; FastWAM e LingBot-VA com as implementações públicas de RoboTwin.
  - Câmera de punho: LIBERO tem uma câmera eye-in-hand; RoboTwin tem duas câmeras de punho. Não informado para o robô real.
- **Perturbação aplicada:** A perturbação é só na linguagem; a cena e o estado inicial do robô ficam fixos.
  - Troca de alvo (In-scene Target Replacement): cada outro objeto manipulável da cena substitui o alvo, mantendo o resto da instrução.
  - Random Noun: todas as expressões de objeto elegíveis são trocadas por substantivos sorteados de um vocabulário de 99 itens.
  - Random Sentence: a instrução é trocada por uma frase gerada de um de dez templates, com substantivos, verbos e adjetivos sorteados.
  - Não há valores físicos (cm, graus ou níveis de ruído).
- **Protocolo:** Avaliação em malha fechada, com pesos congelados. Em LIBERO-Object: 10 cenas × 6 alvos = 60 instâncias. Em real: 6 × 6 = 36 instâncias. Em RoboTwin: 100 rollouts por tarefa, com as mesmas sementes de simulador, configurações de tarefa e limites de episódio entre as condições. Limite de passos: definido por tarefa no benchmark no RoboTwin; LIBERO: não informado. Total de rollouts em LIBERO: não informado de forma consolidada. A Fig. 2 usa um único rollout bem-sucedido por modelo.
- **Métricas:**
  - Tend: fração de tentativas em que a política faz uma aproximação ou tentativa de manipulação comprometida com um alvo.
  - Success: fração de execuções em que a tarefa é concluída segundo o predicado de sucesso nativo do benchmark.
  - Desvio da ação (Eq. 1 e 14): D = (1/(H·C)) Σ_h Σ_c (Â_q − Â_orig)², com C = 7 coordenadas de ação do LIBERO, medido no espaço normalizado, por passo de denoising e camada.
  - Acurácia do probe linear (ridge, z-score, λ por validação cruzada de 5 folds, em [10⁻³, 10]).
  - Partição de variância do NMF semi-compartilhado: U_scene = R²_ST − R²_T e U_target = R²_ST − R²_S.
- **Estatística:** Validação cruzada de 5 folds para escolha de λ nos probes. Não há intervalos de confiança nem testes de hipótese reportados nas tabelas e figuras. A análise de ação é em um único rollout.
- **Resultados principais:**
  1. Em LIBERO-Object, 86,5% a 98,3% das tentativas vão para o alvo original, contra 0,5% a 13,0% para o alvo atual (Tab. 1).
  2. Em execução real, a taxa de pega do alvo original é de 74,2% (π0.5) e 90,8% (GR00T N1.7), contra 5,8% e 3,3% para o alvo atual.
  3. Em LIBERO-Goal, a troca por frase aleatória reduz o sucesso de π0.5 de 98,0 para 11,7 (queda de 88,1 pontos) (Tab. 2).
  4. A parcela de contribuição das instruções na geração de ação em LIBERO é de 25,6% a 27,9% para π0.5, cerca de 1,7% em RoboTwin 2.0 e 9,7% no real.
  5. Os probes de alvo e cena chegam a acurácia próxima do teto nos modelos antes e depois do fine-tuning (Fig. 3).
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - *Direção do erro:* o erro é uma preferência pelo alvo original (escolha de pegar o objeto da cena que a instrução anterior pedia), e não um desvio de posição. O paper chama isso de "scene-conditioned behavioral prior" e não mede a direção geométrica do erro.
  - *Câmera:* RoboTwin Randomized inclui variação de ponto de vista de câmera (Apêndice A.4), mas o paper não analisa como o erro muda com a câmera.
  - *Referencial:* não informado.
  - *Profundidade:* não informado.
  - *Tamanho:* não informado.
  - *Memorização:* o paper afirma que, em LIBERO-Object, "each manipulable object is also represented in the training set", e atribui o viés a correlações cena–tarefa. Não há teste de memorização separado.
- **O que NÃO faz:**
  - Medir a direção ou a forma do erro de alcance: não faz. Mede a escolha do alvo e o sucesso.
  - Girar a câmera e ver se o erro gira: não faz.
  - Mudar o tamanho do objeto: não faz.
- **Limitações declaradas:** O paper afirma que a análise de atenção não estabelece "a causal role" para a falha, e que o probing "does not establish that the decoded information is causally used by the policy". As leituras de ação intermediária "diagnose intermediate representations rather than provide calibrated predictions of executed actions", e o desvio "does not measure movement toward the instructed target". A Fig. 2 usa um único rollout.
- **Código/dados:** não informado. O paper lista apenas repositórios públicos dos modelos (OpenPI, Isaac-GR00T, FastWAM, LingBot-VA, XPolicyLab) e o NMFLibrary.
- **Trechos de prova:**
  1. "all evaluated policies predominantly approach and pick up the incorrect original target associated with the scene"
  2. "86.5%–98.3% of trials are directed toward the original target"
  3. "original-target pickup rates are 74.2% and 90.8% for π0.5 and GR00T N1.7"
  4. "For π0.5, this share is 25.6%–27.9% on LIBERO"
  5. "Random sentences reduce success across all four models and evaluated suites"
  6. "The currently instructed target therefore remains linearly accessible"
  7. "Target information remains encoded, but its participation in action generation and alignment with the instructed object are limited."
  8. "pick up the {target} and place it in the basket"
  9. "all 12 components shift upper-left at every analyzed layer from layer 2 onward"
  10. "On a test set, target identity is recovered with essentially perfect accuracy before and after fine-tuning"

**Nota de conferência:** o texto (linha 180) diz que o sucesso no alvo original vai até 95,3%, mas a Tab. 1 mostra 95,0 para FastWAM. Os números da tabela foram usados aqui.

---

## 2610.17976 — Seeing Depth but Choosing Cues in Vision-Language Models
- **Autores e data:** Zou et al. (Zhengtao Zou, Aalto University; último autor Pekka Marttinen); submetido em 13 Oct 2026
- **Pergunta/objetivo:** Verificar se VLMs usam informação de profundidade para decidir qual objeto está mais perto, ou se se apoiam em pistas do plano da imagem (tamanho aparente e posição vertical).
- **Simulador:** não informado. As cenas são "rendered scenes" (sala com piso xadrez, duas primitivas), mas o renderizador não é nomeado. Controlador: não se aplica. Resolução: 448×448 px nas cenas renderizadas; imagens reais do SUN RGB-D (resolução não informada).
- **Benchmarks e suítes:** cenas renderizadas próprias (4 splits de 500 cenas); SUN RGB-D (Song et al., 2015) para fotos reais; SpatialRGPT-Bench (Cheng et al., 2024), SpatialTunnel e CV-Bench (Tong et al., 2024) como avaliação externa (Apêndice C). Depth Anything 3 (Lin et al., 2025) usado só para pseudo-profundidade no conjunto de desenvolvimento.
- **Tasks exatas:** não se aplica no sentido de manipulação robótica. A tarefa é julgamento pareado de profundidade, com a pergunta em inglês: "Two objects are visible in the image. Which object is closer to the camera? A: the {a}. B: the {b}. Answer with only the letter A or B." Para SUN RGB-D: "Which object is closer to the camera, the {a} or the {b}?" (Apêndice D.3). Nenhuma suíte de tasks de manipulação é usada.
- **Objetos:** primitivas geométricas nas cenas renderizadas (nomes não informados no texto). Nas fotos, categorias de objetos do SUN RGB-D (cada categoria aparece uma vez por imagem; até três pares por imagem); os nomes específicos não são listados.
- **Robô real:** não se aplica. Não há robô nem tentativas de robô.
- **Modelos/checkpoints testados:** Qwen3-VL-4B, Qwen3-VL-8B, Qwen3-VL-32B; LLaVA-OV-1.5-8B; LLaVA-OV-2-8B; InternVL3-8B; InternVL3-38B; Gemma-4-12B; Gemma-4-31B; SpaceThinker (checkpoint Qwen2.5-VL-3B treinado em traços de raciocínio espacial sintéticos, Remyx AI, 2026). Origem dos pesos dos demais: não informada. Câmera de punho: não se aplica. Contagem: o texto diz "eleven VLMs from five families", mas as tabelas listam 9 modelos mais SpaceThinker (10); a contagem de 11 não aparece explicitamente no texto.
- **Perturbação aplicada:** cenas renderizadas: tamanho angular do objeto em faixa de 0.055 a 0.115, com separação mínima de 0.02; posição vertical em faixa de −0.18 a 0.18, com separação mínima de 0.08; profundidade de 2.5 a 7.0 m, com separação mínima de 1.0 m. Condições: consistente, conflito de tamanho, conflito vertical e decorrelacionada (Apêndice D.1). Nas fotos, conflito quando a pista favorece o objeto mais longe; a pista de tamanho usa razão de área ≥ 1.25 (consistente), ≤ 1/1.25 (conflito de tamanho), e razão em [1/1.35, 1.35] (conflito vertical); a pista vertical usa 7% da altura da imagem (Apêndice D.3). Curvas de intensidade de pista (Figura 4) variam tamanho e altura do objeto com profundidade fixa. Controles de imagem: cinza, imagem trocada, embaralhamento de patches.
- **Protocolo:** 500 cenas por split, 4 splits renderizados (2000 cenas); semente base 0, split i usa semente 1000i. Fotos: 947 pares (305 consistentes, 209 conflito de tamanho, 144 conflito vertical, 289 decorrelacionados). Limite de passos: não se aplica (uma passagem direta, resposta A ou B). Total de rollouts: não se aplica; o total de avaliações por modelo é o número de itens acima.
- **Métricas:** acurácia de profundidade = fração de exemplos em que o modelo responde o objeto realmente mais próximo, com 50% como acaso. Acurácia de sinal da sonda: sinal de z = v⊤(cA − cB) contra a ordem de profundidade. Recuperação balanceada R = min{R_size, R_vertical}, com R = fração do gap de conflito recuperado (Eq. 6). Pontuação de cada pista: tamanho usa área de máscara; vertical usa linha do centróide (D.3).
- **Estatística:** intervalos de 95% de Wilson (Figura 12); intervalos de 95% por bootstrap com agrupamento por imagem (Figura 15); intervalos de 95% nas Tabelas 5 e 6 (método não detalhado); bandas de 95% nas curvas da Figura 10. Não há teste de hipótese formal reportado.
- **Resultados principais:**
  1. Cenas renderizadas, Qwen3-VL-8B: acurácia cai para 42.8% em conflito vertical e 50.2% em conflito de tamanho, contra 94.4% em consistente (Seção 3.2 e Tabela 2).
  2. LLaVA-OV-1.5-8B em conflito vertical renderizado: 7.4%, abaixo do acaso.
  3. Intervenção de write-back em Qwen3-VL-8B renderizado: tamanho 50.2% → 90.8%; vertical 42.8% → 71.4%; consistente 94.4% → 99.6% (Tabela 1).
  4. Tabela 5 (renderizado): ganho de +40.6 pp [36.4, 44.8] em conflito de tamanho e +28.6 pp [24.8, 32.6] em vertical para Qwen3-VL-8B; ganhos menores para InternVL3-38B (+5.8 e +8.0) e Gemma-4-12B (+8.6 e +3.6).
  5. Fotos (Tabela 6): Qwen3-VL-8B +1.4 pp [0.3, 6.7] em tamanho e +5.6 pp [2.3, 12.2] em vertical; Gemma-4-12B com −7.7 pp em tamanho.
  6. Conflito vertical reduz mais a acurácia que o de tamanho em 8 de 11 modelos. Na amostra real, o objeto mais baixo é o mais próximo em 76.3% dos pares com separação vertical acima do limiar, e o objeto maior é o mais próximo em 58.1% dos pares com diferença de tamanho acima do limiar.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - *Direção do erro:* o erro vai sistematicamente para a resposta indicada pela pista de conflito. Em Qwen3-VL-8B renderizado, o sinal de profundidade no estado do objeto acerta 99.0% dos exemplos de conflito vertical, enquanto a resposta acerta só 42.8%.
  - *Profundidade:* a ordem correta continua linearmente legível a partir da diferença entre as representações dos dois objetos, inclusive quando o modelo erra (Seção 4). A intervenção (write-back) desloca a resposta na direção dessa leitura.
  - *Tamanho:* o tamanho aparente é uma pista que puxa a decisão. Em Figura 4, aumentar o tamanho aparente de A (com profundidade fixa) aumenta a probabilidade de escolher A; o efeito é gradual, mas não há comparação de inclinações entre tamanho e altura.
  - *Posição vertical:* é a pista mais forte nos dados renderizados, e é também a mais frequentemente correta nas fotos.
  - *Câmera e referencial:* não variados. A câmera é fixa; o paper não gira a câmera nem testa referencial de coordenadas.
  - *Memorização (categoria):* um baseline só por categoria foi testado; ele cobre só 22 de 209 pares de tamanho e 8 de 144 pares de vertical. No conjunto de teste de categorias não vistas, Qwen3-VL-8B teve 84.4% contra 84.5% no total, o que sugere que a leitura não depende só de categoria.
  - *Dependência da imagem:* trocar a imagem por cinza derruba a leitura de Qwen3-VL-8B em fotos de conflito vertical de 82.6% para 40.3% (Tabela 4).
- **O que NÃO faz:**
  - Medir direção ou forma do erro de alcance: não se aplica; não há robô nem alcance. O paper mede apenas acerto ou erro na escolha do objeto mais próximo.
  - Girar a câmera e verificar se o erro gira: não faz. A câmera é fixa em todos os experimentos descritos.
  - Mudar o tamanho físico do objeto: manipula o tamanho aparente (ângulo) como pista, mantendo a ordem de profundidade. Isso não é o mesmo que escalar um objeto e medir se o erro acompanha a escala.
  - Não tem robô, nem avaliação com movimento ou ação.
- **Limitações declaradas:** análise restrita a julgamentos pareados de profundidade e a duas pistas (tamanho aparente e posição vertical). Nas fotos, outras pistas de profundidade não podem ser isoladas, o que pode explicar efeitos menores. O efeito causal varia entre famílias de modelos e domínios. Intervenções falharam em InternVL3 (fotos) e Gemma-4 (efeito prejudicial). Em benchmarks externos, o write-back piora CV-Bench e Qwen3-VL-32B em SpatialTunnel (Tabela 3). O subconjunto de conflito do SpatialRGPT tem só 13 itens. Cinco itens do SpatialRGPT são quase duplicatas de imagens de avaliação.
- **Código/dados:** "Code is available anonymously." Há um repositório anônimo, mas a URL não é informada no texto.
- **Trechos de prova:**
  1. "Across model families and scales, depth judgments systematically shift toward misleading cues." (Abstract)
  2. "On rendered scenes, Qwen3-VL-8B falls to 42.8% under vertical conflict, and LLaVA-OneVision-1.5-8B to 7.4%, both below chance." (Seção 3.2)
  3. "Its conflict produces a larger accuracy drop than size conflict in eight of eleven models, spanning all five families." (Seção 3.2)
  4. "Among pairs whose apparent-size difference exceeds the corresponding threshold, the larger object is closer in 58.1% of cases." (Seção 3.2)
  5. "probe accuracy remains above 97.3% at every language layer above the embeddings on rendered scenes" (Seção 4.1)
  6. "On real-image vertical conflicts, Qwen3-VL-8B falls from 82.6% with the original image to 40.3% with a grey image." (Seção 4.1)
  7. "On rendered scenes, for Qwen3-VL-8B, accuracy rises from 50.2% to 90.8% under size conflict and from 42.8% to 71.4% under vertical conflict" (Seção 5.2)
  8. "Replacing the depth direction with random directions leaves conflict performance near the unmodified model." (Seção 5.3)

---

## 2610.18843 — LIBERO-RIG: A Hardware-Setup Robustness Benchmark for Vision-Language-Action Models
- **Autores e data:** Andrea Yaoyun Cui et al.; submetido em 13 Oct 2026
- **Pergunta/objetivo:** Medir a sensibilidade de modelos VLA a mudanças no próprio hardware e na montagem do robô (câmeras, calibração câmera-braço, ganho e taxa do controlador, ruído de propriocepção, posição da base, altura da mesa e almofadas da garra), mantendo fixas as tarefas do LIBERO.
- **Simulador:** LIBERO, com Franka Panda simulado em MuJoCo [9] via robosuite [10]; versão não informada; controlador não informado; resolução: renderização de 256 px (π0 e π0.5 usam render de 256 px; LingBot-VA reduz de 256 px para 128 px).
- **Benchmarks e suítes:** LIBERO-Spatial, LIBERO-Object, LIBERO-Goal e LIBERO-10 (cada suíte com 10 tarefas e 50 estados iniciais fixos por tarefa). Altura da mesa só se aplica a Spatial e Goal. Condições: 210 (11 eixos × 5 níveis × suítes), mais 4 nominais. Cada condição: 500 episódios.
- **Tasks exatas:** O texto não lista as 40 tarefas. Instruções citadas (em inglês, como no paper):
  - "pick up the black bowl between the plate and the ramekin and place it on the plate" (LIBERO-Spatial, episódio 0 nas Figuras 5 e apêndice F).
  - "put the yellow and white mug in the microwave and close it" (LIBERO-10, citada no Apêndice B.11).
  - Demais tarefas das quatro suítes: não informado.
- **Objetos:** black bowl, plate, ramekin, yellow and white mug, microwave, e a cesta de pick-and-place (basket) da suíte Object.
- **Robô real:** não há robô real; simulação com um único embodiment (Franka Panda). Câmeras reais, tarefas reais e número de tentativas reais: não informado.
- **Modelos/checkpoints testados:** nove braços, com checkpoints indicados no Apêndice J (Tabela 16):
  - OpenVLA-OFT: moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10 (entradas S, W, P)
  - OFT-Plus: Sylvest/openvla-7b-oft-finetuned-libero-plus-mixdata (S, W, P); fine-tune dos autores do LIBERO-Plus
  - π0: openpi pi0_libero (S, W, P)
  - π0.5: openpi pi05_libero (S, W, P)
  - X-VLA: 2toINF/X-VLA-Libero (S, W, P)
  - NORA: declare-lab/nora-long-finetuned-libero-{spatial,object,goal,10} (só S)
  - MolmoAct: allenai/MolmoAct-7B-D-LIBERO-{Spatial,Object,Goal,Long}-0812 (S, W)
  - Cosmos Policy: nvidia/Cosmos-Policy-LIBERO-Predict2-2B (S, W, P)
  - LingBot-VA: robbyant/lingbot-va-posttrain-libero-long (S, W); só LIBERO-10, não ranqueado
  - Câmera de punho: presente em todos, exceto NORA ("NORA does not read the wrist camera").
- **Perturbação aplicada:** 11 eixos, cada um com cinco níveis (s1 a s5):
  1. Orientação da câmera de cena (pitch, yaw, roll): 2 a 25 graus (v ∈ {2, 5, 10, 15, 25}°).
  2. Posição da câmera: 5 a 50 graus de arco e ρ até 1,6×; ladder (5°, 1,05), (10°, 1,10), (20°, 1,20), (35°, 1,40), (50°, 1,60).
  3. Campo de visão (FOV): 45° ± v, com v ∈ {2, 5, 8, 12, 18}°.
  4. Montagem da câmera de punho: 1 a 15 graus e 2 a 30 mm; ladder (1°, 2 mm) a (15°, 30 mm).
  5. Rotação do quadro de ação (calibração mão-olho): 2 a 25 graus em torno da vertical.
  6. Erro de ganho do atuador: ±5% a ±50% (v ∈ {0,05; 0,10; 0,20; 0,30; 0,50}).
  7. Frequência de controle: 25, 10, 50, 5 e 100 Hz, em vez de 20 Hz treinados.
  8. Ruído de propriocepção: de (2 mm, 0,5°) a (50 mm, 8°), aplicado só ao estado reportado à política.
  9. Deslocamento da base do robô: de 1 cm e 2° a 15 cm e 25°.
  10. Altura da mesa: ±1 a ±10 cm (v ∈ {1, 2, 4, 7, 10} cm).
  11. Geometria das almofadas da garra: ±5% a ±25% (pads base 8×4×8 mm).
  - Sinais por episódio tirados de manifestos fixos (107.000 entradas).
- **Protocolo:** 500 episódios por condição (10 tarefas × 50 estados iniciais); 107.000 episódios por modelo de quatro suítes; 881.500 episódios nos nove braços (Apêndice L). Triagem: 21.400 episódios por braço. Pré-check nominal: 400 episódios por modelo. Limite de passos: 220 passos a 20 Hz na suíte Spatial (o orçamento de tempo escala com a taxa); demais suítes: não informado. Sementes: não informado no texto, exceto manifestos fixos e "fixed seed" nas análises estatísticas.
- **Métricas:**
  - Taxa de sucesso bruta por eixo, média sobre condições e comparada ao nominal; taxa agregada (pooled) por nível.
  - Razão ao nominal (ratio to nominal) = taxa no nível / nominal.
  - Critério de não inferioridade: margem de 5% do desempenho nominal; a razão precisa ter IC 95% inteiramente acima de 0,95.
  - Critério de tolerância A: sucesso ≥ 0,80; critério B: ≥ 0,90 da taxa nominal do próprio modelo.
  - Gap de longo horizonte: sucesso em LIBERO-10 menos a média das outras três suítes.
- **Estatística:** bootstrap em cluster sobre as 10 tarefas de cada suíte (5.000 reamostragens; IC 95% percentílico); teste de permutação em blocos (10.000 permutações; p = 1/10.001 quando nenhuma permutação atinge o efeito); testes de sinal pareados com correção de Holm (55 pares; 35 separados); letras compactas; teste exato de Wilcoxon com sinais (p = 0,008 em todos os níveis); tendência de severidade por correlação de Spearman dentro dos blocos.
- **Resultados principais:**
  1. Taxa agregada (Tabela 3, oito modelos de quatro suítes): nominal 0,932 [0,913; 0,948]; s1 0,914 [0,897; 0,929]; s2 0,845; s3 0,767 [0,742; 0,789]; s4 0,591; s5 0,509 [0,481; 0,536].
  2. Eixo mais danoso no nível 3: posição da câmera, com média 0,448 (Tabela 13); orientação da câmera 0,596; ruído de propriocepção 0,931.
  3. OpenVLA-OFT (nominal 0,966): câmera de posição 0,590 e base 0,589 no nível 3 (Tabela 2); OFT-Plus, orientação da câmera 0,867 contra 0,701 do OpenVLA-OFT.
  4. X-VLA (nominal 0,976): rotação do quadro de ação 0,968 e ganho 0,968 (Finding 6), mas câmera de posição 0,295 (Tabela 2).
  5. Controle direto: com 2 cm de ruído injetado no controlador, OpenVLA-OFT cai de 0,960 para 0,470 (Finding 5).
  6. Gap no LIBERO-10 em todos os oito modelos é negativo (Tabela 7): de −0,184 (NORA) a −0,049 (X-VLA) no nível 3.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - Câmera: a posição da câmera é o eixo mais danoso ("Moving the scene camera to a new mount cuts success nearly in half"). A câmera de punho ajuda pouco: OFT-Plus "is within 0.02 of OpenVLA-OFT" na montagem da câmera de punho.
  - Referencial: a rotação do quadro de ação (executed action a′ = R(ẑ, d·v) a) é a única perturbação de direção do movimento; X-VLA, que usa pose absoluta, quase não cai (0,968 contra 0,976 nominal). Não há medida de direção ou forma do erro de alcance; só sucesso.
  - Profundidade: não isolada. A posição da câmera inclui ρ (dolly de 1,05 a 1,60×), mas o resultado não é separado por profundidade.
  - Tamanho: não há perturbação do tamanho do objeto. Só a almofada da garra varia em escala (±5% a ±25%); o paper diz que "opening width does not explain the degradation".
  - Memorização: não testada diretamente. Appendix H diz que um sucesso em episódio em que o objeto alvo fica invisível para a câmera movida "cannot be read as memorization", e o autor retirou uma afirmação anterior nesse sentido. Finding 5 usa "suggesting reliance on vision", sem teste de memorização.
- **O que NÃO faz:**
  - (a) Não mede direção nem forma do erro de alcance; mede só taxa de sucesso (os sinais são amostrados por episódio, mas o erro não é analisado).
  - (b) Gira a câmera (orientação, posição, FOV), mas não verifica se o erro gira junto com a câmera; a leitura é só de sucesso.
  - (c) Não varia o tamanho do objeto; a escala variada é a da almofada da garra.
  - Também não usa robô real e não tem medida de segurança ou de contato; a métrica é só sucesso por episódio.
- **Limitações declaradas:** Seção 4: "All measurements are collected in simulation, using one embodiment, with one axis perturbed per episode." "Raw success rates reflect both baseline task proficiency and robustness, and uncertainty intervals are based on ten tasks per suite." Apêndice E: 10 clusters são poucos e a cobertura dos IC não foi verificada. Apêndice B: o "tracking witness" é fraco na suíte Goal ("a tracker limitation, not a task property"). NORA e MolmoAct ficam abaixo do nominal publicado; a causa não foi isolada.
- **Código/dados:** o texto diz que o benchmark e os manifestos serão liberados, mas não traz URL: não informado.
- **Trechos de prova:**
  1. "We present LIBERO-RIG, a benchmark that perturbs only the robot’s hardware and setup while holding every LIBERO task fixed."
  2. "Each axis has five severity levels, yielding 210 conditions across the four LIBERO suites."
  3. "Pooled success falls from 0.932 to 0.767 at the middle severity and 0.509 at the highest severity."
  4. "Moving the scene camera to a new mount cuts success nearly in half"
  5. "The controller executes each command using the true joint values, while the policy receives the arm state as an input vector"
  6. "Only the first severity level is free."
  7. "All measurements are collected in simulation, using one embodiment, with one axis perturbed per episode."
  8. "Robustness training transfers only to the axes represented in training."
  9. "We verify that every condition has been solved, either a controller with access to the fault parameters or at least one evaluated model"
  10. "a benchmark of camera perturbations alone would call OFT-Plus robust."

---

## 2610.20840 — A Phenomenology of Neural Geometry in Vision-Language-Action Models
- **Autores e data:** Mozes Jacobs et al.; submetido em 14 Oct 2026 (v1), última revisão em 2 Nov 2026 (v3)
- **Pergunta/objetivo:** Descrever a forma (geometria realizada) com que variáveis de controle de manipulação, como posição do efetuador, distância ao alvo e abertura da garra, são representadas dentro de políticas VLA, indo além de saber se a variável é apenas legível por sonda linear.
- **Simulador:** MolmoSpaces (Kim et al., 2026), com casas ProcTHOR (Deitke et al., 2022). Versão não informada. Controlador: a própria política MolmoBot (VLM mais action expert com flow matching, chunks de 10 passos). Resolução das imagens: não informado.
- **Benchmarks e suítes:** não informado. O paper não usa um benchmark nomeado para avaliar a política; usa MolmoBot "on numerous benchmarks (Deshpande et al., 2026)" apenas como justificativa da escolha do modelo, sem nomear os benchmarks.
- **Tasks exatas:** O paper não lista tasks de benchmark. Usa duas famílias de instrução por template, com o objeto e o receptáculo como variáveis: pick, com a instrução "Pick up the X", e pick-and-place, com "Pick up the X and place it in or on the Y". Cita por nome apenas uma instrução de exemplo na Fig. 32: "Pick up the white and green brush from the table and hang it on the wall". Não há lista de tasks nomeadas além disso.
- **Objetos:** Objeto-alvo genérico (X) e receptáculo (Y) sorteados nas casas ProcTHOR; não há lista de objetos nomeados. Exemplo único na Fig. 32: pincel branco e verde ("white and green brush").
- **Robô real:** Não há robô real próprio. Os experimentos reais usam o dataset DROID (Khazatsky et al., 2024), com os modelos π0.5 e MolmoAct2. Câmeras da DROID: não informado. Tasks: episódios de pick e pick-and-place do DROID; número de tentativas próprias: não informado. Há um episódio gravado de varredura do pulso ("one recorded wrist-roll episode"), que é de dado do DROID e não de execução própria.
- **Modelos/checkpoints testados:** MolmoBot (Deshpande et al., 2026), π0.5 (Physical Intelligence et al., 2025b) e MolmoAct2 (Fang et al., 2026). Checkpoints exatos: não informado. Câmera de punho: MolmoBot usa uma câmera exocêntrica fixa e uma câmera de punho (wrist) montada no efetuador; para π0.5 e MolmoAct2 o paper não detalha as câmeras além de "one frame per camera at each query".
- **Perturbação aplicada:** Não há perturbação de câmera, de ângulo ou de tamanho de objeto como estímulo de erro. As intervenções são: (a) teleporte do alvo para até 16 posições por cena, com distância de 0 a 70 cm; (b) teleporte do braço para 10 poses por cena, cruzadas com 5 posições do objeto; (c) contato forçado por teleporte do objeto em passos de 1 cm, com 4 poses por tipo; (d) varredura da junta do pulso (Franka joint 7) de −172,8° a +172,8° em 38 ângulos, e edições de ±20° e ±40° na representação; (e) congelamento do braço em momentos de referência de cada fase. Limiar de perto/longe: 15 cm, com faixas de 15–70 cm para longe.
- **Protocolo:** Dados de simulação: rollouts naturais de pick (1.008 episódios, 196 casas); teleportes de objeto (906 cenas); teleportes cruzados braço×objeto (945 cenas); rollouts de pick-and-place (530 episódios, 181 casas, 63% de sucesso). Validação cruzada de 5 folds com casas mantidas fora do treino. Sementes: não informado. Limite de passos por episódio: não informado. Número total de rollouts: não informado de forma consolidada. Dados reais: 100 episódios do DROID amostrados a cada 8 passos (3.321 queries) e 2.000 episódios de pick-and-place.
- **Métricas:**
  - R² de sonda ridge held-out (EE e alvo). Dentro da cena: R² após subtrair a média da cena.
  - Erro relativo da equivariância (mapa linear ou Procrustes sobre a subespaço de rank 3). Embaralhar dá erro 1,00.
  - Curvatura: mediana do ângulo entre segmentos consecutivos de ~7 cm do caminho projetado, por faixa de distância mão–objeto.
  - Similaridade de Procrustes entre modelos: 1 menos a disparidade de Procrustes após centralizar, escalar para norma unitária e ajustar rotação, reflexão e escala uniforme. Nulo: alvo embaralhado.
  - Acurácia do LDA de contato (com linha de base majoritária de 65%) e AUC.
  - Acurácia balanceada do LDA de fase (média das acurácias por fase; acaso 0,25).
  - Erro angular mediano da direção ao alvo, comparado com 33,1° (média de treino) e 19,0° (oráculo com média da cena).
  - Taxa de inversão (flip) da garra: fração de edições que invertem o sinal do comando de garra.
  - Cosseno entre sondas de perto e de longe, comparado com a mediana de cossenos de duas metades independentes (split-half).
- **Estatística:** Intervalo de confiança de 95% na Fig. 5d (média ± IC 95%) e na Fig. 19 (IC 95%). Validação cruzada de 5 folds com casas mantidas fora. Teste de embaralhamento (nulo) para a similaridade de Procrustes. Teste de ceiling de split-half para os cossenos. Não há teste de hipótese formal reportado.
- **Resultados principais:**
  1. Posição do efetuador no VLM: R² de 0,92 (camada 20) e posição do alvo: R² de 0,75 (camada 21), com rank 3 suficiente. Erro por eixo dentro da largura da garra.
  2. Distância ao alvo: ao apagar 32 direções de longe, o R² de longe cai de 0,84 para perto de zero, enquanto o R² de perto fica em 0,71. O cosseno entre a sonda de perto e a de longe é 0,04, contra um teto de split-half de cerca de 0,23.
  3. Contato: LDA com 91,3% de acurácia held-out, contra 65% da linha de base majoritária (AUC 0,954).
  4. Congelamento do braço: aumenta em 43 pontos percentuais a fração de passos com garra fechada durante o alcance, e reduz em 68 pontos durante o place; no transporte não muda.
  5. Pulso: uma edição de ±20° ou ±40° produz uma rotação decodificada de 0,33±0,08 por grau escrito. Mantida a cada consulta, as correções se acumulam e o pulso gira de 1,0 a 1,3 vez o ângulo escrito, em sentido oposto.
  6. Dados reais (DROID): R² de EE de 0,78 a 0,92 nos três modelos; R² de orientação do pulso de 0,52 a 0,69. A similaridade de Procrustes entre modelos supera o nulo embaralhado em todas as variáveis; os valores do nulo citados no texto são de 0,00 a 0,02 (garra e distância) e de 0,11 a 0,18 (pulso e posição do EE). Os valores exatos de similaridade estão só na Fig. 8.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - *Direção:* a direção ao alvo é lida por uma única sonda, com erro angular mediano de 11,7° contra piso de 33,1° (treino) e 19,0° (oráculo). Dentro de 15 cm o erro sobe, mas a média por célula ainda aponta para o alvo, com coerência de 0,98 além de 40 cm contra 0,77 dentro de 7,5 cm. Isso não mede erro de alcance da política.
  - *Câmera:* o VLM recebe duas câmeras (exo e punho). O contato é decodificável a partir de patches da câmera de punho já na primeira camada, enquanto os patches da câmera exo chegam a nível semelhante só nas camadas do meio. Não há teste de rotação de câmera.
  - *Referencial:* posições de EE e alvo são rotuladas no referencial da base do robô, a partir do simulador.
  - *Profundidade:* a distância ao alvo é codificada em duas réguas quase ortogonais, uma de metros para longe e uma de centímetros para perto, com corte em 15 cm. No DROID a mesma estrutura reaparece, com estrutura mais nítida em π0.5 e MolmoAct2 do que em MolmoBot.
  - *Tamanho:* não testado. Não há variação do tamanho do objeto.
  - *Memorização:* não testado diretamente. Há validação com casas mantidas fora do treino, mas não há teste de memorização de cenas ou trajetórias.
- **O que NÃO faz:**
  - Medir a direção ou a forma do erro de alcance: não faz. O paper mede a geometria das ativações, não o erro de alcance da política.
  - Girar a câmera e ver se o erro gira: não faz. Não há experimento de rotação de câmera.
  - Mudar o tamanho do objeto: não faz.
- **Limitações declaradas:** Não há seção de limitações explícita. O texto afirma que a taxonomia é supervisionada ("Our taxonomy is supervised"), e que o dado real não tem a informação privilegiada da simulação, como poses de objeto e intervenções no meio do rollout. Afirma também que o MolmoBot é avaliado em dado real fora da distribuição de treino simulada.
- **Código/dados:** https://github.com/goodfire-ai/vla-geometry
- **Trechos de prova:**
  1. "leave wrist orientation an open arc rather than a circle"
  2. "erasing 32 far directions drops far R2 from 0.84 to near zero"
  3. "with a cosine of 0.04 against a split-half ceiling of"
  4. "Held at every query, the corrections compound"
  5. "lowers it by 68 points during place"
  6. "An LDA probe trained on natural rollouts decodes contact with 91.3% accuracy."
  7. "The sweep traces an open curve: its endpoints, nearly the same physical pose, lie far apart."
  8. "Pick up the X and place it in or on the Y"
  9. "Pick-and-place rollouts (530 episodes, 181 houses, 63% success)."
  10. "EE position is linearly decodable in all three models"

---

## 2611.24360 — Towards Pose-Robust Few-Shot Vision-Language-Action Models
- **Autores e data:** Wenhao Li et al. (Shandong University; Shenzhen Loop Area Institute; Harbin Institute of Technology, Shenzhen); submetido em 18 de novembro de 2026
- **Pergunta/objetivo:** Tornar uma VLA ajustada com poucas demonstrações robusta a deslocamentos de câmera e de base do robô, sem calibração no teste, sem dados perturbados e sem mudar a arquitetura, via canonicalização ancorada no mundo (WACO).
- **Simulador:** LIBERO sobre robosuite/MuJoCo ("robosuite/MuJoCo environment"); versão não informada. Controlador: controlador de espaço operacional ("operational-space controller"). Resolução: a simulação não declara resolução explicitamente; o texto cita "a 2562 image" e "2562 third-person view". Política com entrada de 224×224 explícita só no robô real.
- **Benchmarks e suítes:** LIBERO-PoseShift (novo, proposto neste paper; suítes LIBERO-Spatial e LIBERO-10); trilha de câmera da LIBERO-Plus (1.599 variantes); benchmark LIBERO padrão para o ajuste.
- **Tasks exatas:** LIBERO-PoseShift usa 10 tasks de LIBERO-Spatial e 10 de LIBERO-10 (lista completa não informada no texto). Instruções citadas por nome na Fig. 5: LIBERO-Spatial, "pick up the black bowl between the plate and the ramekin and place it on the plate"; LIBERO-10, "pick up the book and place it in the back compartment of the caddy". A trilha LIBERO-Plus usa o conjunto inteiro sem lista de nomes. Robô real: quatro tasks nomeadas no texto, sem instruções em inglês literais: Lemon to Basket; Color Matching ("placing the instructed block in the cup of the same colour"); Toy on Shelf ("placing a plush toy on the upper tier of a wire shelf"); Toast into Toaster ("inserting a slice into a slot whose clearance is far below the object size").
- **Objetos:** LIBERO: black bowl, plate, ramekin, book, caddy (além dos objetos das demais tasks LIBERO não listados). Robô real: lemon, toy fruits, white basket; coloured blocks e cups; plush toy e two-tier wire shelf; slice of toast, plate e toaster.
- **Robô real:** UR5e com garra Robotiq 2F-85. Câmeras: RealSense D435i externa em tripé (RGB-D, 640×480, 30 Hz) para a cena, e D435i de punho (RGB) fixa no efetuador. Tasks: 4, com 50 demonstrações teleoperadas cada, em uma única posição de câmera e base. Tentativas: 20 por task e condição, com 4 tasks × 4 condições = 80 por método por condição. Total consolidado: não informado.
- **Modelos/checkpoints testados:** Todos partem do checkpoint público π0.5 base ("public π0.5 base checkpoint [4]") ajustado com LeRobot, exceto onde indicado. Na trilha LIBERO-Plus, o checkpoint público LIBERO é ajustado por mais 10k passos. Variantes: B1 (receita oficial de poucas demonstrações); B1 + 2D aug (crop e rotação do openpi); B2 (dados do W1, sem runtime); align-and-replay (front end + canal B sobre B1); base gauge e camera gauge (só âncora do braço); GT oracle (com as poses verdadeiras); W1 (só augmentation de treino); WACO (W1 + runtime); WACO runtime em B1; WACO runtime em B1 + 2D aug. Câmera de punho: usada pelas políticas (o texto diz que o checkpoint público usa "the wrist camera", e no robô real a entrada inclui "the wrist RGB"); a âncora de mundo e o canonicalizador não alteram o punho.
- **Perturbação aplicada:** LIBERO-PoseShift (Tabela II): Câmera, translação uniforme em bola, rotação uniforme por eixo. L1 ≤2 cm e ±3°; L2 ≤5 cm e ±5°; L3 ≤10 cm e ±10°. Base, translação em disco e yaw: L1 ≤2 cm e ±3°; L2 ≤5 cm e ±8°; L3 ≤10 cm e ±15°. Pixels: no L3 um alvo se move 31 px (translação) e 42 px (yaw) na imagem 2562. LIBERO-Plus: órbitas de até 75° e distância de até 2×. Real (Tabela S1): câmera 7,2 cm e 4,5°; base 10 cm e 0°; ambos 6,5 cm, 5,8° e base 10 cm. O texto principal diz que a base foi movida "8 cm to the left and 6 cm forward", o que não bate com a Tabela S1; o conflito fica registrado.
- **Protocolo:** LIBERO-PoseShift: 10 tasks × 10 condições (limpa + 3 tipos × 3 níveis) × 10 episódios por suíte = 2.000 episódios por modelo (200 por célula). LIBERO-Plus: um episódio por variante (1.599), três seeds de avaliação. Treino: 50 demonstrações por task (ou 10 e 20 na análise de poucas demonstrações); 10k passos, batch global 32, AdamW, lr 2,5×10⁻⁵, cosseno. Seeds de treino: não informado (o texto diz "one perturbation seed shared by all methods"). Limite de passos por episódio: não informado (o homing conta no orçamento de episódio, sem número). Tempo por tentativa real: 60 s. Total de rollouts: não informado consolidado.
- **Métricas:** Taxa de sucesso = sucessos / episódios. Sucesso no robô real: "a trial counts as successful only when the complete task-specific criterion is satisfied without human intervention, within 60 s". Métricas do estimador: erro mediano e de 90º percentil de Δ T̂c e Δ T̂b, em mm e graus, contra a pose verdadeira. Gate: resíduo fora do plano acima de 2 cm ou 2° rejeita a estimativa; piso de ruído de 5 mm e 0,5°; "catastrophic estimate" é o que excede 2 cm ou 1,5°. A média "Avg" é sobre as condições deslocadas. Definição de "sucesso" para LIBERO-Plus (critério por episódio): não informado.
- **Estatística:** IC de Wilson 95% (Tabela de métricas e Fig. 9); diferenças abaixo de 2 pontos "lie within the Wilson 95% intervals and are not interpreted". Não há teste de hipótese formal nem bootstrap no texto.
- **Resultados principais:**
  1. LIBERO-PoseShift (Tabela VI): média de condições deslocadas de 74,0% (B1) para 87,2% (WACO), +13,2 pp. Oracle GT sobre W1: 88,7%.
  2. Base L3: B1 63,0% (queda de 21,5 pp frente a 84,5% limpo); WACO 86,5%.
  3. LIBERO-Plus, protocolo liberado: público 62,5%; WACO 93,7% (92,4% média de três seeds), contra Cross-View AC 87,2%.
  4. Robô real: média de condições deslocadas de 43,3% (B1) para 80,0% (WACO), +36,7 pp; oracle 85,4%.
  5. Poucas demonstrações (10 por task): B1 63,2%; WACO 82,4% (+19,2 pp); com 50, +13,2 pp.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - *Direção do erro:* não mede direção nem forma do erro de alcance; mede taxa de sucesso e erro do estimador de pose (mm e graus).
  - *Câmera:* faixa de sucesso em L1/L2/L3 (B1 cai 17,0 pp em câmera L3; WACO fica em 87,0% em câmera L3). Órbitas de até 75° na LIBERO-Plus.
  - *Referencial:* a diferença entre protocolo de base e referencial do mundo é medida. Base L3 custa 22,0 pp no protocolo base-frame contra 10,5 pp no referencial do mundo do LIBERO, o que os autores tratam como vazamento de protocolo.
  - *Profundidade:* a ablação mostra que a profundidade de referência estática custa 1,3 pp (85,9%) e a homografia de plano custa 0,8 pp (86,4%); os autores concluem que "the warp is not the bottleneck" em tais deslocamentos. O sistema exige RGB-D no teste.
  - *Tamanho do objeto:* não testado.
  - *Memorização:* a tese é que a política "memorised" a extrínseca câmera-base das demonstrações (resumo). Medida indireta: B2 (dados de W1, sem runtime) ganha 7,1 pp sobre B1, mas fica 6,1 pp atrás do WACO. Com poucas demonstrações, o ganho cresce (+19,2 com 10).
- **O que NÃO faz:**
  - Medir direção ou forma do erro de alcance: não faz.
  - Girar a câmera e verificar se o erro gira junto: não faz. Varia a orientação (±10° por eixo em L3; órbitas de 75° na LIBERO-Plus), mas mede só sucesso e erro de pose estimada.
  - Mudar o tamanho do objeto: não faz.
- **Limitações declaradas:** Não há seção de limitações com esse título no texto. Limitações apontadas: (a) o estimador exige RGB-D no teste; (b) o gate desativa o canal em 23 de 41 estimativas catastróficas, mas também desativa 9 precisas (erros sem canonicalização); sem o gate, 23 estimativas erradas seriam aplicadas em 240 resets; (c) 10 das 18 estimativas catastróficas que passam pelo gate são deslizes de 11–16 cm ao longo de uma mesa sem textura; (d) a maior parte das falhas restantes está nas órbitas mais largas; (e) fundo ocluído por uma caixa desativa o canal de imagem (WACO cai para 72,5% com o gate; 40% sem); (f) com 67 tarefas da LIBERO-Plus sem estimativa usável, o sistema roda sem canonicalização.
- **Código/dados:** página do projeto: https://peacelwh.github.io/WACO/ (citada no resumo). Repositório de código separado: não informado.
- **Trechos de prova:**
  1. "a bumped tripod or a base re-docked a few centimetres away makes it reach for the wrong place"
  2. "raising shifted success by 13.2 points in simulation and by 36.7 points on the real robot"
  3. "the public checkpoint scores 62.5%"
  4. "WACO has the best average of all methods that receive no ground truth"
  5. "B2 sees exactly W1’s samples and gains 7.1 points over B1"
  6. "base L3 costs 22.0 points under the base-frame protocol but only 10.5 in LIBERO’s world frame"
  7. "The gate disables the channel of 23 of the 41 catastrophic estimates and wrongly disables 9 accurate ones"
  8. "In Fig. 9, B1 stays between 89 and 93% up to 4∘ of injected yaw error"

---

## 2611.24455 — Homeward: No Place Like the Training View
- **Autores e data:** Mingyang Lyu et al.; submetido em 18 Nov 2026 (v1), revisado em 4 Dec 2026 (v3)
- **Pergunta/objetivo:** Verificar até onde um VLA congelado pode ser recuperado de trocas de câmera de terceira pessoa sem calibrar a câmera de deploy e sem treinar nada, reprojetando a observação para o viewpoint de treino (Homeward).
- **Simulador:** LIBERO-Plus / MuJoCo, renderizado pelo backend GPU EGL (versão do MuJoCo não informada). Controlador: não informado além de action chunking de 8 passos no OpenVLA-OFT, π0.5 e π0 (texto: "8-step action-chunking policies"). Resolução das imagens: não informada em pixels para a simulação; o VGGT roda a 518 px (bfloat16); a restauração é feita "at policy resolution" (valor não informado).
- **Benchmarks e suítes:** LIBERO-Plus Camera (1.599 variantes em LIBERO-Spatial, Object, Goal e Long, com 376, 396, 408 e 419 variantes); AnyCamVLA Orbits; CamRand; Camera Drift; Lens Change; LIBERO-Plus não-câmera (2.400 variantes em seis categorias: Background Textures, Language Instructions, Light Conditions, Objects Layout, Robot Initial States e Sensor Noise); episódios com câmera limpa.
- **Tasks exatas:** O texto não lista as tasks do LIBERO pelo nome nem com instruções em inglês. Usa as suítes LIBERO-Spatial, Object, Goal e Long e diz "the four LIBERO suites [26]". Nomes de tasks no apêndice: não informado. Os nomes citados são só das suítes.
- **Objetos:** Só aparece "mugs" (Apêndice M, linhas de falha com canecas no LIBERO-Long). Os outros objetos não são nomeados; o texto fala em "the target object" e "objects" de forma genérica.
- **Robô real:** Nenhum. O texto diz que estender o método a robôs físicos é "an important next step" (trabalho futuro). Câmeras, tasks e número de tentativas reais: não se aplica.
- **Modelos/checkpoints testados:** OpenVLA-OFT, π0.5, π0 e OpenVLA, todos "official LIBERO checkpoints" com pesos congelados (fonte exata do repositório não informada no texto). Restauração: VGGT-1B (principal), π3 (alternativa, Tab. 7/S7). Baseline AnyCamVLA (view synthesis com LVSM, ajustado em renders do LIBERO-Plus, citado como [14]). OpenVLA-OFT+ (ajustado em mais de 20.000 trajetórias perturbadas do LIBERO-Plus, citado como [8]). LVSM zero-shot com pesos RealEstate10K. Câmera de punho: o modelo recebe a imagem da câmera de punho W_t, que fica inalterada em todos os experimentos; não se testa câmera de punho variável.
- **Perturbação aplicada:**
  - LIBERO-Plus Camera: azimute, elevação, distância e rolagem no lugar, em cinco níveis de severidade; exemplo da Fig. 1 com 34° de azimute e 15° de elevação. Valores exatos por nível não informados no texto.
  - AnyCamVLA Orbits: pequeno, médio e grande offset, "up to 15 cm radial distance and 60° azimuth".
  - CamRand: posições aleatórias em esferas de três raios em torno de C⋆, com alvo de trabalho jitterado e rolagem aleatória; valores dos raios não informados (texto cita "largest radius").
  - Camera Drift: translação e rotação contínuas de C⋆ até a pose orbital AnyCamVLA em 120 passos de controle.
  - Lens Change: campo de visão de 45° para 55° ou 35°, com extrínsecos fixos.
  - Ruído de calibração testado no Apêndice E: 5 mm/0,5°, 10 mm/1°, 20 mm/2°.
- **Protocolo:** Camera LIBERO-Plus: 1 episódio por variante, estado inicial 0 (1.599 episódios por método). AnyCamVLA Orbits: 50 estados iniciais por task em Long e 10 nos demais (500 episódios por offset em Long, Tab. S2). CamRand: 300 episódios por suíte, 1.200 no total. Drift: 1.200 episódios. Lens: 800 episódios. Câmera limpa: 100 por suíte (400). Não-câmera: 2.400. Total: cerca de 300.000 rollouts em circuito fechado (abstract). Sementes: três sementes no Apêndice T (π0.5 e π0 em todas as 1.599 variantes). Limite de passos por episódio: não informado.
- **Métricas:**
  - Taxa de sucesso (%) do episódio, sem definição de critério de sucesso além da do LIBERO-Plus.
  - Erro de ângulo da ação inicial: "1–4∘ angular error".
  - Erro de magnitude do passo: "misjudges step magnitude by 17–28%".
  - Qualidade de depth/imagem: MAE em níveis de intensidade contra frames de treino (4,5–6,0 para π3/VGGT; 32–55 sem correção).
  - Limiares do gate de movimento: rotação abaixo de 0,5°, translação abaixo de 1% da profundidade mediana da cena, diferença de foco abaixo de 10%.
  - Rejeição de "flying pixels": pixel é descartado se a profundidade diferir mais de 3% de um vizinho imediato.
  - Pixel estático: diferença absoluta média de cor abaixo de 12 de 255.
- **Estatística:** McNemar exato pareado (p<0,05 e p<10⁻³¹ para o total); IC de 95% por bootstrap que reamostra as 40 tasks (20.000 sorteios); Wilcoxon sinalizado por task (p<0,01 para todos os modelos no total); teste de sinal por task.
- **Resultados principais:**
  - LIBERO-Plus (1.599 variantes), OpenVLA-OFT: 62,5 → 77,6 (+15,1); π0.5: 76,5 → 95,1 (+18,6); π0: 68,0 → 91,2 (+23,2); OpenVLA: 3,6 → 26,4 (+22,8).
  - Oráculo com geometria privilegiada (LIBERO-Goal, OpenVLA-OFT): 79,7 → 90,4. Com VGGT sem braço cinemático ("scene restoration only"): 72,8, abaixo da política sem correção.
  - Comparado com AnyCamVLA com câmera verdadeira no total: +9,9 em π0.5 e +3,8 em π0; atrás em 3,1 em OpenVLA-OFT.
  - Nível 5 de severidade (Fig. 3): OpenVLA-OFT de 22,0 para 53,8; π0.5 de 55,6 para 92,6.
  - Órbita larga em Long (AnyCamVLA): Homeward atrás de 15,2 pontos em OpenVLA-OFT com câmera verdadeira.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - Direção do erro: mede só o ângulo da ação planejada inicial (1–4° de erro angular) e o erro de magnitude do passo (17–28%; 3–10% com re-renderização oracular). Não mede o erro de posição do efetuador nem a forma do erro de alcance.
  - Câmera: sim, com 1.599 variantes, rotação em azimute/elevação/rolagem, deslocamentos 6-DoF, drift contínuo e troca de lente. Erro de estimativa de câmera: mediana de 1,0° e 5,4 cm no total, percentil 90 de 2,3° e 9,1 cm (Tab. S13); sobre 53 variantes de Object com pull-back, erro de posição acima de 20 cm.
  - Referencial: o alvo da restauração é o frame da câmera de treino (C⋆). Não compara origens ou eixos de pointmap. Compara com o frame de referência com o robô desenhado, sem restauração (Tab. S1: OpenVLA-OFT em Object, 12,6% com referência e robô, contra 45,7% da política congelada e 50,3% com Homeward).
  - Profundidade: sim. VGGT contra oráculo: MAE 4,5–6,0 contra 4,6–6,2; sem correção 32–55. Remover as bordas de profundidade dá até +4,8 pontos sobre a restauração de cena sozinha.
  - Tamanho do objeto: não testa.
  - Memorização: parcial. Referência de outra tarefa custa até 0,9 ponto no Goal e 7 a 21 pontos no Long; referência de outro estado inicial muda até 4 pontos.
- **O que NÃO faz:**
  - Medir a direção/forma do erro de alcance: não mede o erro do alcance como vetor espacial; mede só o ângulo da ação planejada (1–4°) e o erro de magnitude (17–28%).
  - Girar a câmera e ver se o erro gira: não faz. A rotação de câmera é um deslocamento de entrada; não há análise de que o erro acompanha a rotação.
  - Mudar o tamanho do objeto: não faz.
- **Limitações declaradas:** Exige o viewpoint de treino C⋆ calibrado uma vez e o modelo URDF do robô (Seção 3.1). Estimativa monocular de translação deriva em órbitas largas (mediana de translação de 2 cm em órbitas pequenas para 7 cm em grandes); em órbitas largas, AnyCamVLA calibrado vence. Não testado em robôs físicos. Apenas simulação. Gate de movimento nunca disparou em 4.797 trials com câmera deslocada e 600 trials de lente. OpenVLA-OFT cai em Object com pull-back (5,7% em 53 variantes com erro de posição acima de 20 cm). Latência de 0,25 s por consulta ainda não é compensada (Apêndice K).
- **Código/dados:** Não informado (o texto não traz URL de código nem de dados).
- **Trechos de prova:**
  1. "from 62.5%, 76.5%, 68.0%, and 3.6% to 77.6%, 95.1%, 91.2%, and 26.4%"
  2. "restores OpenVLA-OFT on LIBERO-Goal from 79.7% to 90.4% overall"
  3. "closed-loop success drops to 72.8%"
  4. "the policy’s initial planned motion still points in roughly the right direction (1–4∘ angular error), but misjudges step magnitude by 17–28%"
  5. "the thin, moving robot arm is severely torn and scattered across depth planes"
  6. "we evaluate all 1,599 variants (one episode per variant from initial state 0)"
  7. "All comparisons are paired on identical episodes using exact McNemar tests [28]"
  8. "Extending Homeward from simulation to physical robots is an important next step"

---

## 2611.32206 — Seeing Is Not Reaching: Instruction Shortcuts Override Visual Grounding in Vision-Language-Action Models
- **Autores e data:** Qing Zhang et al.; submetido em 24 Nov 2026
- **Pergunta/objetivo:** Quando o alvo é movido, a grounding visual de um VLA se perde, fica sem uso ou é sobrescrita por outro efeito da instrução? O paper propõe o Pathway-Separated Guidance (PSG), que amplifica o efeito de grounding e suprime o atalho de instrução sem treino.
- **Simulador:** LIBERO e suas variantes (LIBERO-PRO, LIBERO-Plus, LIBERO-CF), com um braço robótico em simulação. Versão não informada; controlador não informado; resolução em pixels não informada (o texto dá 256 patches por câmera, e 64 tokens visuais no SmolVLA).
- **Benchmarks e suítes:**
  - LIBERO original: Spatial, Object, Goal, Long.
  - LIBERO-PRO, perturbações Position e Task, em Object, Goal e Spatial (Long excluída).
  - LIBERO-Plus, perturbação Layout (1.525 episódios).
  - LIBERO-CF, subconjuntos Spatial, Object e OOD.
  - Grade própria sobre LIBERO-Goal (objetos bowl, cream cheese e wine bottle movidos para seis novas posições cada) e grade de Object (dez objetos, cada um em seis novos lugares).
- **Tasks exatas:** O paper usa as suítes padrão e as variantes do LIBERO-PRO e LIBERO-CF. As instruções abaixo estão nas tabelas por tarefa do material suplementar (Tabelas S14, S15, S17 e S21), em inglês.
  - LIBERO-Spatial (10): "pick up the black bowl between the plate and the ramekin and place it on the plate"; "pick up the black bowl next to the ramekin and place it on the plate"; "pick up the black bowl from table center and place it on the plate"; "pick up the black bowl on the cookie box and place it on the plate"; "pick up the black bowl in the top drawer of the wooden cabinet and place it on the plate"; "pick up the black bowl on the ramekin and place it on the plate"; "pick up the black bowl next to the cookie box and place it on the plate"; "pick up the black bowl on the stove and place it on the plate"; "pick up the black bowl next to the plate and place it on the plate"; "pick up the black bowl on the wooden cabinet and place it on the plate".
  - LIBERO-Object (10): "pick up the alphabet soup and place it in the basket"; "pick up the cream cheese and place it in the basket"; "pick up the salad dressing and place it in the basket"; "pick up the bbq sauce and place it in the basket"; "pick up the ketchup and place it in the basket"; "pick up the tomato sauce and place it in the basket"; "pick up the butter and place it in the basket"; "pick up the milk and place it in the basket"; "pick up the chocolate pudding and place it in the basket"; "pick up the orange juice and place it in the basket".
  - LIBERO-Goal (10): "open the middle drawer of the cabinet"; "put the bowl on the stove"; "put the wine bottle on top of the cabinet"; "open the top drawer and put the bowl inside"; "put the bowl on top of the cabinet"; "push the plate to the front of the stove"; "put the cream cheese in the bowl"; "turn on the stove"; "put the bowl on the plate"; "put the wine bottle on the rack".
  - LIBERO-Long (10): "put both the alphabet soup and the tomato sauce in the basket"; "put both the cream cheese box and the butter in the basket"; "turn on the stove and put the moka pot on it"; "put the black bowl in the bottom drawer of the cabinet and close it"; "put the white mug on the left plate and put the yellow and white mug on the right plate"; "pick up the book and place it in the back compartment of the caddy"; "put the white mug on the plate and put the chocolate pudding to the right of the plate"; "put both the alphabet soup and the cream cheese box in the basket"; "put both moka pots on the stove"; "put the yellow and white mug in the microwave and close it".
  - LIBERO-PRO Position: Object, Goal e Spatial usam as mesmas instruções das suítes padrão (conferido para Object, Spatial e para a tarefa 0 de Goal). Os objetos deslocados e as distâncias estão na Tabela S15, por exemplo "pick up the ketchup and place it in the basket (38.2 cm)" e "pick up the orange juice and place it in the basket (25.6 cm)".
  - LIBERO-PRO Task, Object (10): "pick the cream cheese and place it in the basket"; "pick the alphabet soup and place it in the basket"; "pick the tomato sauce and place it in the basket"; "pick the ketchup and place it in the basket"; "pick the milk and place it in the basket"; "pick the bbq sauce and place it in the basket"; "pick the orange juice and place it in the basket"; "pick the butter and place it in the basket"; "pick the salad dressing and place it in the basket"; "pick the chocolate pudding and place it in the basket".
  - LIBERO-PRO Task, Goal (10): "open the bottom drawer of the cabinet"; "put the plate on the stove"; "put the wine bottle in the bowl"; "open the top layer of the drawer and put the cream cheese inside"; "put the plate on the top of the drawer"; "push the cream cheese to the front of the stove"; "put the wine bottle in the bowl"; "turn off the stove"; "put the wine bottle on the plate"; "put the cream cheese on the rack".
  - LIBERO-PRO Task, Spatial (10): "pick the akita black bowl not between the plate and the ramekin and place it on the plate"; "pick the akita black bowl next to the cookie box and place it on the plate"; "pick the akita black bowl next to the plate and place it on the plate"; "pick the akita black bowl on the top of the cabinet and place it on the plate"; "pick the akita black bowl on the top of the wooden cabinet and place it on the plate"; "pick the akita black bowl on the cookie box and place it on the plate"; "pick the akita black bowl on the stove and place it on the plate"; "pick the akita black bowl on the top of the cabinet and place it on the plate"; "pick the akita black bowl next to the ramekin and place it on the plate"; "pick the akita black bowl on the stove and place it on the plate".
  - LIBERO-CF Spatial (15): "pick up the cookie box and place it on the plate"; "pick up the ramekin and place it on the plate"; "pick up the cookie box and place it on the plate"; "pick up the cookie box and place it on the plate"; "pick up the ramekin and place it on the plate"; "pick up the ramekin and place it on the plate"; "pick up the black bowl on the cookie box and place it on the plate"; "pick up the cookie box and place it on the plate"; "pick up the cookie box and place it on the plate"; "pick up the black bowl next to the ramekin and place it on the plate"; "pick up the ramekin and place it on the plate"; "pick up the black bowl next to the plate and place it on the plate"; "pick up the black bowl on the wooden cabinet and place it on the plate"; "pick up the black bowl on the wooden cabinet and place it on the plate"; "pick up the ramekin and place it on the plate".
  - LIBERO-CF Object (10): "pick up the cream cheese", "butter", "tomato sauce", "salad dressing", "milk", "bbq sauce", "ketchup", "orange juice", "alphabet soup", "chocolate pudding", cada uma seguida de "and place it in the basket".
  - LIBERO-CF OOD (15): "pick up the coke can" (×3), "pick up the cup" (×3), "pick up the beer" (×3), "pick up the apple" (×3), "pick up the banana" (×3), cada uma seguida de "and place it on the plate".
  - Tarefas-exemplo do texto: "Pick up salad dressing and place it in basket." (Figuras 2 e 3); "pick up the bowl and place it on the stove", "turn on the stove" e "pick up the bowl, place it on the stove, and then turn on the stove" (Seção 2.4); "pick up the alphabet soup" trocada por "pick up the tomato sauce" (Seção 4.2).
- **Objetos:** alphabet soup, cream cheese, salad dressing, bbq sauce, ketchup, tomato sauce, butter, milk, chocolate pudding, orange juice, black bowl, plate, ramekin, cookie box, wooden cabinet, stove, basket, wine bottle, rack, moka pot, white mug, yellow and white mug, microwave, book, caddy, coke can, cup, beer, apple e banana.
- **Robô real:** não há experimento com robô real; "all scenes ... run in simulation with one robot arm" (Apêndice E). Câmeras reais, tarefas reais e número de tentativas reais: não informado.
- **Modelos/checkpoints testados:** (Tabela S11, com versões)
  - OpenVLA-OFT (checkpoint libero-spatial-object-goal-10, versão 638918f3d1; a Figura 1 usa o checkpoint libero-object).
  - SmolVLA (smolvla_libero, a24f1f3804).
  - TurboVLA (TurboVLA, 9cdb576ed9).
  - π0-FAST (pi0_fast_libero, d59b9cc921).
  - π0 (pi0_libero, 20205f127b).
  - π0.5 (pi05_libero, 42d571bd87), usado como base do PSG e do CAG.
  - Métodos treinados, não ranqueados: RSS† (RSS_pi05_cfg_libero_caption, d992b3fe7b) e APT† (apt_models, cd98ada16d); CAG-VA† (pi05-libero-VA).
  - Câmera de punho: usada pelo π0.5 (Seção 4.1 "main- and wrist-camera images"). Nos demais: não informado.
- **Perturbação aplicada:**
  - LIBERO-PRO Position: troca o objeto pedido com outro, mantendo a instrução; o objeto pedido fica no lugar de treino de outro objeto. Distâncias por tarefa da Tabela S15, de 17,9 a 38,2 cm (por exemplo, 17,9 cm para alphabet soup; 22,0 cm para cream cheese; 25,1 cm para salad dressing; 38,2 cm para ketchup).
  - LIBERO-PRO Task: mantém a cena e pede outro objeto (Task-paired usa cinco cenas do Object, tarefas 0, 3, 6, 8 e 9).
  - LIBERO-Plus Layout (1.525 episódios).
  - LIBERO-CF: instruções alternativas viáveis para cenas do LIBERO.
  - Tabela 2: bowl, cream cheese e wine bottle movidos para seis posições novas cada, em faixas de deslocamento < 20 cm, 20–30 cm e > 30 cm (4, 4 e 10 cenas, com 10 episódios por cena).
  - Grade de Object: dez objetos, cada um no lugar de treino e em seis novos lugares (cerca de 17 cm ou 27 cm, conforme a Figura 7(a)); valores exatos por lugar: na Tabela S19.
- **Protocolo:**
  - Cada célula de LIBERO, Position e Task: 500 episódios (10 tarefas × 50 estados iniciais, 0 a 49), com uma única semente de ruído (7).
  - Limite de passos (Tabela S10): 220 (Spatial), 280 (Object), 300 (Goal), 520 (Long); Position e Task usam os mesmos limites por suíte.
  - Repetição com a semente 17 no PSG (Tabela S6): 500 episódios por linha.
  - Estudo de cortes: 200 episódios por condição (estados 0 a 19; sementes 7 e 17); repetição com 250 episódios por corte (estados 0 a 49; semente 7).
  - Tabela 2: 10 episódios por cena (estados 6 a 15).
  - Pesos do PSG (a = 5, b = 1) escolhidos em 11 tarefas de desenvolvimento (estados 6 a 15), que se sobrepõem a parte dos episódios avaliados.
  - Total de rollouts: não informado (o paper não soma).
  - Modelo fixo: π0.5 com chunk de 10 ações e execução de 5 por replanejamento, e 10 passos de Euler.
- **Métricas:**
  - Reach: porcentagem de episódios cujo primeiro fechamento da garra (first close) cai no objeto pedido. Em tarefas sem preensão, usa-se o primeiro contato.
  - Succ.: sucesso pela checagem do próprio benchmark, independente do primeiro fechamento.
  - First close: primeiro passo em que o comando da garra muda de aberto para fechado, creditado ao objeto ou acessório mais próximo.
  - Critério conservador: não conta fechamentos no objeto pedido quando ele está em outro lugar de treino.
  - Atenção de nome: atenção dos tokens do nome sobre os patches da câmera principal, dividida pela média da imagem (razão).
  - Efeito de grounding: v_g = v − v[I_m↛N]; efeito direto: v_d = v − v[A↛ℓ]; sampler do PSG: ṽ = v + a·v_g − b·v_d nas seis dimensões de movimento (a = 5, b = 1).
- **Estatística:** O paper não reporta intervalos de confiança nem testes estatísticos. Resultados são contagens em episódios, com uma semente principal; a repetição com outra semente (Tabela S6) é a única verificação de variância.
- **Resultados principais:**
  1. Tabela 1, LIBERO-PRO Position Object, π0.5: Reach 22,0% e Succ. 16,6%; com PSG: Reach 52,6% e Succ. 40,8%.
  2. Tabela 1, Position (média das três suítes), Reach de 62,6% com π0.5 para 76,5% com PSG; no original LIBERO, sucesso de 96,7% para 95,2%.
  3. Tabela 2, LIBERO-Goal, alvo movido mais de 30 cm: Reach de 24% (π0.5), 50% (PSG) e 81% (empurrão na direção verdadeira); Succ. de 6%, 13% e 18%.
  4. Tabela 3, LIBERO-CF Object: Reach de 7,4% (π0.5) para 28,4% (PSG), contra 13,6% do CAG.
  5. Seção 3.3, cortes de caminho em 200 episódios: corte do grounding reduz os alcances de 29 para 0; corte direto os aumenta de 29 para 64.
  6. Tabela S2(a), atenção de nome (razão): π0.5 com 6,38 vezes a média da imagem sob o próprio nome, contra 1,30 com outro nome; π0 com 0,79 contra 0,85.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - Direção: não mede o vetor do erro de alcance. Mede onde o primeiro fechamento cai, como categoria (objeto pedido, lugar de treino, outro lugar; Tabela S1: "796 of 800 episodes" para cinco modelos no lugar de treino, em Position). Mede também o cosseno entre v_g e a direção garra-alvo ao longo dos replanejamentos, para dez objetos (Figura 5a), e diz que "for most of the ten tested objects, the grounding effect vg already points toward the target".
  - Câmera: o grounding usa só a câmera principal ("we block only main-camera image tokens from reading name tokens"); a câmera de punho é descrita como relevante para atenção de ação perto da garra ("particularly through the wrist camera", Figura 4), sem valores numéricos no texto.
  - Referencial e profundidade: a distância garra-objeto é usada como referência na Figura 4 (atenção de ação cai com a distância), mas não há perturbação de profundidade nem análise de referencial.
  - Tamanho: não há manipulação de tamanho de objeto; o paper não mede o efeito do tamanho.
  - Memorização: é o eixo central. Afirma-se que a instrução recupera "the requested object's training location" (atalho de instrução), e o estudo de cortes mede a contribuição de cada caminho: "Familiar scenes conceal the shortcut" (199 de 200 alcances nas cenas originais, com corte direto).
- **O que NÃO faz:**
  - (a) Não mede direção nem forma do erro de alcance (vetor de erro, ângulo ou magnitude); só a categoria do lugar do primeiro fechamento e o cosseno de v_g com a direção ao alvo.
  - (b) Não gira a câmera para verificar se o erro gira com ela.
  - (c) Não altera o tamanho do objeto como variável experimental.
  - Também não há robô real nem intervalos de confiança.
- **Limitações declaradas:** Apêndice E: os cortes são aplicados a π0.5 e π0, e o PSG só foi avaliado em π0.5 (com um controle em π0). Tudo roda em simulação com um braço, e as tabelas principais usam uma única semente de ruído. Os cortes não separam completamente grounding e atalho: informação de instrução que passou para os tokens de imagem também pode puxar a mão para o lugar de treino. O PSG só amplifica o grounding existente: para BBQ sauce, a atenção de nome não distingue o objeto e o PSG não adiciona alcances; além de 30 cm, na grade de Object, adiciona poucos alcances. Os pesos foram escolhidos em tarefas de desenvolvimento cujos estados iniciais 6 a 15 fazem parte dos episódios avaliados.
- **Código/dados:** https://github.com/QZhang2111/psg (citado no cabeçalho do paper como "Code")
- **Trechos de prova:**
  1. "yet often reach for an object’s training location after it has been moved."
  2. "masking the grounding pathway reduces target reaches from 29 to 0"
  3. "On LIBERO-PRO Object under Position perturbations, PSG raises the target-reaching rate from 22.0% to 52.6% and task success from 16.6% to 40.8%"
  4. "name attention follows the moved target while the arm still takes the instruction shortcut"
  5. "Only π0.5’s name attention averages well above the image average, and only under the object’s own name."
  6. "Cutting the grounding pathway reduces π0.5’s reaches from 29 to 0"
  7. "Cutting the direct pathway increases π0.5’s reaches from 29 to 64"
  8. "Whole-instruction guidance can reinforce the shortcut."
  9. "Each original LIBERO, Position, and Task cell contains 500 episodes (10 tasks × 50 start states), evaluated with a single noise seed."
  10. "PSG uses a=5 and b=1 throughout"

---

## 2612.05956 — The Camera Changes the Image, Not the Physics: Learning Robot Policies from View-Independent Consequences
- **Autores e data:** Tuan Van Vo et al.; submetido em 3 Dec 2026
- **Pergunta/objetivo:** Verificar se um world model de vídeo condicionado à ação, treinado só em viewpoints canônicos, prevê a consequência de uma ação em viewpoints novos (RQ1), e se usar essas previsões como crítico congelado torna a política robusta a viewpoints novos sem perder sucesso canônico (RQ2; método ViCoL).
- **Simulador:** RoboCasa (versão não informada); controlador não informado. Avaliação LIBERO-Plus: robosuite 1.4.0 e MuJoCo 3.2.3. Resolução: políticas recebem cada vista a 256×256 (no LIBERO-Plus e no robô real); resolução de renderização do RoboCasa não informada.
- **Benchmarks e suítes:** RoboCasa (24 tarefas de cozinha, Franka Emika Panda); LIBERO-Plus (suítes LIBERO, 10.030 tarefas de teste em sete tipos de perturbação); robô real Franka Research 3 com 3 tarefas próprias.
- **Tasks exatas:** O texto não lista as 24 tasks do RoboCasa. Cita 12 pelo nome, com instruções em inglês quando o texto dá:
  - CloseDoubleDoor: "close the cabinet doors" (legenda da Fig. 7).
  - OpenSingleDoor: "open a single door" (legenda da Fig. S5).
  - PnPCounterToStove: "move an object from the counter to the stove" (legenda da Fig. S5).
  - TurnOffSinkFaucet: "turn off the sink faucet" (legendas da Fig. 5 e Fig. S6).
  - TurnOnStove: "turn on a burner of the stove" (legenda da Fig. S6).
  - OpenDrawer, PnPCabToCounter, TurnOffMicrowave, CoffeePressButton, TurnOffStove: citadas por descrição no texto da Fig. S2 ("opening a drawer", "moving an object from a cabinet to the counter", "pressing the button of a microwave or a coffee machine", "turning a stove knob on and off"); instrução exata: não informado.
  - CoffeeServeMug e PnPStoveToCounter: só citadas pelo nome (Fig. S4); instrução: não informado.
  - Real: "pick up the blue plate from the white basket and place it in the dish rack" (plate); "pick up the pink mug from the table and place it in the black mug holder" (mug); "open the bottle by unscrewing the green cap and drop the cap on the table" (bottle cap).
- **Objetos:** RoboCasa: objetos específicos não informados; as instruções citadas falam em "the cabinet doors", "a single door", "an object", "the faucet", "a burner", "the microwave" e "a coffee machine". Real: caneca rosa (pink mug) e holder preto (black mug holder), prato azul (blue plate), cesto branco (white basket), rack de louça (dish rack), tampa verde (green cap) da garrafa.
- **Robô real:** Franka Research 3; duas câmeras Intel RealSense D455 (vista de terceira pessoa em tripé e câmera de punho); 640×480 a 30 fps, gravado a 10 Hz e dado à política a 256×256 por vista. Tasks: plate, mug e bottle cap. Demonstrações: 40 por task (20 de cada uma de duas poses canônicas). Tentativas: 50 por task e por condição (canônica, novel view e shaking camera).
- **Modelos/checkpoints testados:** GR00T N1.6 [7] (com checkpoint público ajustado no LIBERO [7] para o LIBERO-Plus); π0 [8]; Diffusion Policy [13]; baselines de comparação: AnyCamVLA [23], ReViWo [50], VILA [31], Spatial Forcing [37], Cosmos-Policy [36], X-WAM [20], DreamGen [30]; world model base Cosmos-Predict2-2B [1] (e Wan2.2-TI2V-5B em teste secundário). Câmera de punho: sim em todos os modelos (a política recebe a vista de punho; no RoboCasa a câmera de punho não se move).
- **Perturbação aplicada:** RoboCasa Random-6D: todas as câmeras externas são deslocadas por um offset 6-DoF fixo por episódio (Tab. S12): lateral esquerda (−0,38 m, 0, 0; rot. 22°, 0, 0), lateral direita (0,38 m; rot. −22°), elevada (0,28 m em y; rot. −18° em θ), mais distante (−0,44 m em f; rot. 16° em θ), composta (0,34 m, 0,26 m, −0,34 m; rot. −30°, −20°, 0). Jitter gaussiano por episódio: 0,02 m e 2°. Câmera de punho não se move. LIBERO-Plus: sete tipos de perturbação (câmera, robô, linguagem, luz, fundo, ruído, layout), com 1.599 variantes de câmera. Real: câmera posicionada em nova posição aleatória antes de cada episódio ("Novel view") ou movida durante a execução ("Shaking").
- **Protocolo:** RoboCasa: 24 tasks × 3 sementes × 10 episódios = 720 episódios por condição; 50 demonstrações humanas por task, 100 vistas de treino por task (50 canônicas + 50 cópias renderizadas). LIBERO-Plus: 10.030 tarefas, um episódio por tarefa, no máximo 720 passos, seed 7; 13.672 episódios de treino. Real: 50 tentativas por task e condição. Treinamento do ViCoL: 20.000 atualizações no crítico e no teacher (batch 128 e 112); world model: 10⁴ atualizações. Limite de passos no RoboCasa: não informado.
- **Métricas:**
  - Taxa de sucesso (%) por episódio; no LIBERO-Plus, sucesso é a checagem de sucesso do simulador ao fim do episódio.
  - Métricas de world model: motion-weighted MSE, LPIPS, DINOv2 similarity, SSIM, IF e PA (DreamGen Bench, em % do score do vídeo gravado), com keyframes a cada 32 quadros (1,6 s).
  - Distância de ação: a distância entre a ação canônica e a ação em novel view, dividida pela mediana da distância entre ações canônicas de dois estados diferentes da mesma task (1 significa "tão distante quanto dois estados diferentes").
  - Estado "mistaken": quando a ação em novel view fica mais perto da ação canônica de outro estado do que da sua própria.
- **Estatística:** Intervalos de 95% de Newcombe (combinando intervalos de Wilson) para os ganhos no RoboCasa (Tab. S5); intervalos de LIBERO-Plus calculados com base no número de tarefas por tipo (Fig. S1); sem teste de significância nos experimentos reais (contagens de 50 tentativas).
- **Resultados principais:**
  - RoboCasa, novel view (Random-6D, Tab. 2): GR00T N1.6 imitação 47,4% → ViCoL 60,3% (+12,9); π0 14,6% → 39,2% (+24,6); Diffusion Policy 7,6% → 31,1% (+23,5).
  - RoboCasa, canônico: GR00T N1.6 imitação 70,1% → ViCoL 71,1% (+1,0; IC 95% [−3,7; 5,7]).
  - LIBERO-Plus, total (10.030 tarefas): π0 45,2% → 54,4%; GR00T N1.6 82,8% → 90,6%.
  - Real, novel view: plate 8/50 → 27/50; mug 7/50 → 21/50; bottle cap 5/50 → 19/50 (Tab. S7; texto: "from 10–16% to 38–54%").
  - Ações em novel view (Tab. S6, cinco tasks): estados mistaken de 28,5% (pretrained) e 41,3% (imitação) para 16,1% (ViCoL).
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - Câmera: sim. Random-6D com deslocamento de até 0,44 m e 30° (Tab. S12). Robustez por viewpoints novos em simulação e no robô real.
  - Referencial: sim, em parte. O offset é dado no frame da primeira câmera externa; a consequência do mesmo estado vista de câmeras canônicas e movidas tem cosseno 0,96 (Tab. S4).
  - Erro de ação: mede a magnitude da diferença de ação entre vistas (distância de ação normalizada; Fig. 7; Tab. S6: mediana 0,29 → 0,18 em CloseDoubleDoor, por exemplo), não a direção ou a forma do erro. No CloseDoubleDoor, a distância mediana cai de 0,31 com imitação para 0,18 com ViCoL (Tab. S6).
  - Profundidade: não. Não usa profundidade nem testa efeito de profundidade.
  - Tamanho do objeto: não.
  - Memorização: não testa diretamente. Mostra que mais atualizações de imitação não melhoram a vista nova (42–47% de 10k a 100k atualizações, Fig. 6), o que é um teste de treino prolongado, não de memorização.
- **O que NÃO faz:**
  - Medir a direção/forma do erro de alcance: não faz. Mede magnitude de distância entre ações e contagem de estados "mistaken", não o vetor do erro de alcance.
  - Girar a câmera e ver se o erro gira: não faz. O offset tem componentes de rotação (Tab. S12), mas não há teste de se o erro de ação gira com a câmera.
  - Mudar o tamanho do objeto: não faz.
- **Limitações declaradas:** Tarefas com horizonte curto: o teacher lê previsões de 0,6 s no RoboCasa e 1,6 s no robô; o world model ainda deforma a garra ou o objeto (Fig. S14). No shaking, mais da metade das tentativas reais continua falhando (Tab. S7). Robôs cujas câmeras se movem com eles não foram testados. Crítico e world model são treinados uma vez por setup de robô. Comparações com baselines do LIBERO-Plus diferem em dados e receita de treino. Amostras reais pequenas (50 tentativas por condição).
- **Código/dados:** Página do projeto: vovantuan1999a.github.io/vicol-project (citada no cabeçalho do texto). Código e dados em repositório: não informado.
- **Trechos de prova:**
  1. "ViCoL is the most robust to novel views on all three backbones, without losing canonical success."
  2. "from 14.6% to 39.2% for π0 and from 7.6% to 31.1% for Diffusion Policy."
  3. "ViCoL raises success over imitation on all three backbones"
  4. "Random-6D tests novel views. It renders each test episode e with all external cameras moved rigidly by a random 6-DoF offset"
  5. "Success is averaged over 24 tasks with 30 episodes each (720 per condition, three seeds shared by all methods)"
  6. "The consequence of each proposed action is then supervised by three terms:"
  7. "ViCoL makes the policy less likely to mistake a novel view for a different moment of the task."
  8. "it raises the share of mistaken states from 28.5% for the pretrained policy to 41.3%"

---

## 2612.21161 — Which VLAs Learn a Grasp That Transfers to New Object Positions?
- **Autores e data:** Zhengcheng Shen et al.; submetido em 13 Dec 2026
- **Pergunta/objetivo:** Verificar quais VLAs aprendem uma pega que se transfere para novas posições de objeto, isolando a etapa de pega com o harness Sketch no teste de troca de posição do LIBERO-PRO.
- **Simulador:** Simulador do LIBERO (nome e versão não informados; o texto cita LIBERO-Object [9] e LIBERO-PRO [1]). Controlador: não informado na simulação; o teste real usa MoveIt com cinemática inversa e controlador de trajetória de juntas. Resolução: não informada na simulação; no robô real, 224 px.
- **Benchmarks e suítes:** LIBERO-Object; LIBERO-PRO, teste de troca de posição (position swap); LIBERO-PRO, célula de tarefa (task cell); segunda célula de troca gerada de forma independente (replicação, Sec. IV-B5); GraspGen como referência sem VLA.
- **Tasks exatas:** O texto não lista as tasks pelo nome. Usa o modelo de instrução "pick up the X" (ou a frase de treino que começa com isso), em que X é o objeto circulado no esboço. A suíte é descrita como "ten tasks" (dez tasks do LIBERO-Object), sem listagem. Objetos citados por nome: alphabet soup, salad dressing, ketchup, basket (destino do transporte). Nenhuma instrução completa em inglês é listada no texto.
- **Objetos:** Simulação: alphabet soup, salad dressing, ketchup, basket (destino). Demais objetos do LIBERO-Object: não informado. Robô real: três esponjas (a esponja-alvo é uma delas).
- **Robô real:** Braço Franka; câmeras frontal e de punho, 224 px; task: pegar a esponja-alvo entre três esponjas, com a instrução fixa. Sucesso: segurar a esponja mais de 10 cm acima da mesa em até 350 passos, em uma única tentativa. Tentativas: 20 episódios por condição (Tabela II). Demonstrações: conjunto completo de 20 (esponjas reposicionadas em grade de 9 células) e conjunto de 4 (esponja sempre na célula superior esquerda).
- **Modelos/checkpoints testados:**
  - π0.5 (checkpoint LIBERO publicado, referências [7, 42]): câmera de cena + punho (S+W).
  - π0.5 LoRA (próprio): LoRA sobre o π0.5 base com as 500 demonstrações do LIBERO-Object, taxa de aprendizado 5×10⁻⁵, batch 24, 12k passos (3,9 épocas); S+W.
  - OpenVLA-OFT (checkpoint público LIBERO-Object [8]): S+W.
  - SimVLA (checkpoint público LIBERO-Object [44]): S+W.
  - VLA-Adapter (checkpoint público LIBERO-Object [46]): S+W.
  - X-VLA (checkpoint público LIBERO-Object [47]): S+W.
  - UniVLA (checkpoint público LIBERO-Object [45]): só câmera de cena (S), sem punho.
  - Probe (Jiang et al. [3]): ViT-B/14 do DINOv2 mais MLP, cerca de 90M parâmetros, recebe índice de task e não linguagem; S+W.
  - GraspGen [24]: skill de pega, sem VLA.
  - Quais usam câmera de punho: todos exceto UniVLA.
- **Perturbação aplicada:**
  - Troca de posição: cada alvo movido 16 a 26 cm para a posição original de outro objeto; instrução, índice de task, conjunto de objetos e predicado de meta mantidos.
  - Célula de tarefa: objetos ficam onde estavam e um objeto diferente vira a meta.
  - Hover test: pinça acima do alvo deslocado, vertical ou inclinada 15° ou 30°, em 8 azimutes, com altura de 6, 7, 8 ou 9 cm da caixa de colisão do alvo.
  - Estado: deslocamento de 10 cm em ±x ou ±y na posição do efetuador reportada, mantendo imagens e orientação.
  - Câmeras misturadas: vista de cena de um quadro e vista de punho de outro, separados por no mínimo 10 cm, com direções para a posição de treino diferindo mais de 45°.
  - Real: esponja-alvo em 9 células de uma grade.
- **Protocolo:**
  - Sem harness (280 passos): π0.5, LoRA, OpenVLA-OFT, VLA-Adapter e probe com 100 episódios rodados pelos autores; SimVLA, X-VLA e UniVLA com resultados publicados [1, 44].
  - Com harness: limite de passos por tentativa de 200 (350 para VLA-Adapter, 600 para X-VLA); 3 tentativas de pega; 500 episódios para os dois checkpoints de π0.5 na troca e para GraspGen no original; 100 para as demais políticas e para GraspGen na troca; 100 por política na célula de tarefa (texto e legenda da Tabela I).
  - Sementes: LIBERO-PRO gera cenas sem semente fixa; os episódios usam estados iniciais 0 a 9 (runs de 100) e 0 a 49 (runs de 500). Sementes do robô real: não informado.
  - Total de rollouts: não informado.
  - Hover test: 680 poses (10 tasks), 543 renderizadas, 420 na faixa de hand-off; 809 comparações (404 contra B e 405 contra C).
  - Real: 20 episódios por condição.
- **Métricas:**
  - Sucesso final (harness): predicado de meta do próprio benchmark, lido uma vez após o rollout, depois da pega pela VLA e do transporte e colocação pelo harness.
  - Lifted: fração de episódios em que a VLA segura o objeto e o levanta; a pega para quando o objeto está seguro e elevado 5 cm.
  - S|L: sucesso final condicionado a ter havido lift.
  - Sucesso na primeira tentativa: episódio resolvido por uma única pega da política (usado na Sec. IV-E).
  - Hand-off: mão a 6 cm da superfície do objeto circulado (6 a 9 cm em 94% dos episódios; mediana 7 cm).
  - On-spot: alvo realocado a até 3 cm de uma posição usada por outro alvo no treino; off-spot: os demais episódios.
  - Net motion: movimento lateral previsto em direção ao alvo menos o movimento lateral de volta à posição de treino, nas primeiras cinco ações previstas, medido em 371 quadros com alvo a mais de 2 cm de distância lateral. Unidade não informada.
  - Teste de identidade vs posição (hover): fração de comparações em que Q fica mais perto de A (mesmo objeto) do que de B (mesma posição).
  - Sensibilidade ao estado: fração do deslocamento de 10 cm que a ação acompanha (para X-VLA, fração do deslocamento dos alvos absolutos).
  - Índice de câmera: diferença de movimento previsto com câmeras misturadas; positivo quando a política se localiza onde a câmera de cena mostra o braço.
- **Estatística:**
  - Intervalos de 95% na Tabela I (método de intervalo não informado para as proporções); intervalos de 90% bootstrap sobre as 10 tasks (Fig. 3); intervalo de 90% sobre tasks (teste de câmera).
  - Testes: valores de p reportados (p=0,004 e 0,027 para comparações com GraspGen; p=0,003, p=0,044, p=0,054, p=0,14, p=0,001 etc.), sem nome do teste no texto.
  - Correlações: ρ (tipo não informado), por exemplo ρ=0,95 entre as duas células e ρ=0,91 entre net motion e sucesso off-spot.
- **Resultados principais:**
  - Troca de posição sem harness: π0.5 LoRA 5,0% (própria) e π0.5 18,0%; oito políticas caem de 96,8–100% (original) para 0–18%.
  - Com harness, troca: π0.5 LoRA 86,8% [83,6; 89,5] e π0.5 82,0% [78,4; 85,1]; lift de 93,8% e 92,4%.
  - GraspGen (sem VLA): 60,0% [50,2; 69,1] na troca; no off-spot, 44%, contra 70% do OpenVLA-OFT e 64% do SimVLA.
  - Task cell com harness: π0.5 94,0%, LoRA 79,0%, SimVLA 66,0%, OpenVLA-OFT, UniVLA, VLA-Adapter e probe de 21 a 30%, X-VLA 8,0%.
  - Real: 15/20 a partir de perto com o modelo de 3k passos e conjunto completo, 8/20 a partir da pose de repouso; com 4 demonstrações, 10/20 perto em 1k passos e 0/20 na pose de repouso.
  - Dados por objeto: 5 demonstrações por objeto dão 73%; 1 por objeto dá 49%; 25 e 12,5 por objeto dão 71% e 72%.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - Direção lateral (net motion): +0,25 a +0,36 (π0.5 ×2 e SimVLA); +0,14 (OpenVLA-OFT); +0,10 (UniVLA); −0,06 (VLA-Adapter); −0,04 (probe); −0,59 (X-VLA, que recua 0,64). Trata-se do movimento previsto, não do erro de alcance.
  - Memorização: UniVLA, VLA-Adapter e X-VLA têm 63 a 80% de sucesso on-spot e 0 a 37% off-spot; net motion correlaciona com sucesso off-spot (ρ=0,91, p=0,003). Os quatro mais fortes não diferem significativamente entre on-spot e off-spot.
  - Referencial de estado: X-VLA segue 66% do deslocamento de 10 cm; OpenVLA-OFT, SimVLA e probe mudam no máximo 6%; VLA-Adapter só muda em arredondamento bfloat16; π0.5 não recebe estado.
  - Câmera (mistura de vistas): VLA-Adapter +0,67 [0,60; 0,74], próximo de +0,75 sem mistura; SimVLA +0,35; LoRA +0,16; OpenVLA-OFT +0,08; probe −0,01.
  - Identidade vs posição (hover): pixels escolhem A em 5% das comparações e SigLIP em 40%; a entrada da cabeça de ação escolhe o objeto em 6 a 24% das comparações para seis políticas e em 54% e 58% para os dois π0.5.
  - Profundidade: testada só como altura de hand-off (6 a 9 cm); não há fator de profundidade variado. Tamanho do objeto: não testado.
- **O que NÃO faz:**
  - Medir direção/forma do erro de alcance: não. Mede a direção do movimento lateral previsto nas primeiras cinco ações sobre o alvo deslocado, não o vetor do erro de alcance nem sua forma.
  - Girar a câmera e ver se o erro gira: não. Não há rotação de câmera. A inclinação de 15° ou 30° gira a pinça; a mistura de câmeras troca vistas e não gira nenhuma.
  - Mudar o tamanho do objeto: não.
- **Limitações declaradas:**
  - Uma suíte em um simulador e um teste real pequeno.
  - SAM 2 erra alguns objetos (ketchup em 26 de 50 episódios de troca).
  - A análise do Sec. IV-C é correlacional sobre oito políticas que diferem em mais que arquitetura.
  - Net motion medido no primeiro chunk, não em malha fechada.
  - Hipóteses da discussão (Sec. V-A) não são causas estabelecidas.
  - Célula gerada sem semente fixa: diferenças pequenas entre políticas fortes não devem ser lidas de uma célula.
- **Código/dados:** Nenhuma URL no texto. Os autores dizem que o harness, os scripts de avaliação e os arquivos das células de troca e de tarefa serão liberados. URL: não informado.
- **Trechos de prova:** Não foram gravadas citações literais em inglês, para respeitar o limite de citação de material protegido. Localizadores no arquivo de entrada (linha, termo-chave que deve aparecer na linha):
  1. L61, "82.0%" (π0.5 com harness na troca)
  2. L61, "86.8%" (LoRA com harness na troca)
  3. L63, "60%" (GraspGen na troca)
  4. L210, "+0.25 to +0.36" (net motion)
  5. L213, "ρ=0.91" (net motion vs off-spot)
  6. L213, "63 to 80%" (on-spot de UniVLA, VLA-Adapter, X-VLA)
  7. L220, "+0.67" (teste de câmera do VLA-Adapter)
  8. L243, "73%" (5 demonstrações por objeto)
  9. L251, "15 of 20" (real, conjunto completo, perto)
  10. L258, "26 of 50" (erro de SAM 2 no ketchup)
  11. L208, "809 comparisons" (hover test)

## Problemas do arquivo de entrada
- O texto termina na Conclusão. Não há referências, apêndice nem tabela de tasks; as citações numeradas [1] a [53] não podem ser resolvidas.
- Linhas espúrias (`##aftertitle:`, lista de autores repetida) e "Fig. , bottom left" sem número de figura.
- Tasks pelo nome, nome e versão do simulador e intervalos de método não estão no texto.

---

## 2612.23524 — A Few Minutes of Robot Motion Make Location Words Usable for a VLA
- **Autores e data:** Shen et al. (Zhengcheng Shen, Florian Fleckner, Volodymyr Shcherbyna, Jiaming Wang, Jens Lambrecht, Linh Kästner); submetido em 15 Dez 2026
- **Pergunta/objetivo:** Verificar se duas medidas baratas, palavras de direção relativas ao gripper com recorte de câmera em movimento (L) e 18 minutos de movimento sem preensão (+M), permitem que um VLA encontre o alvo quando as posições dos objetos são trocadas, sem novas demonstrações humanas de preensão.
- **Simulador:** LIBERO (suíte LIBERO-Object) e RoboTwin 2.0 (8 tarefas bimanuais, Apêndice D). Versão não informada. Controlador: script para coletar movimento sem contato, mais um planejador de movimento no "reach harness" (traz a mão a 6 cm do alvo). Resolução das imagens: não informado (o recorte tem 30 cm de largura física, sem resolução em pixels).
- **Benchmarks e suítes:** LIBERO-Object; benchmark de troca de posição de [1], seguindo LIBERO-PRO [54]; split in-domain de 200 episódios do LIBERO-Object original; RoboTwin 2.0 [4]. Citados apenas como trabalho relacionado: COLOSSEUM [37] e LIBERO-Plus [9].
- **Tasks exatas:** O texto não lista as 10 tasks do LIBERO-Object. Cita a forma geral "pick up the ketchup and place it in the basket" (com "comprises ten pick-and-place tasks of the form"). Tasks/alvos nomeados no texto: ketchup, butter, milk, chocolate pudding (os quatro alvos frontais). RoboTwin 2.0: oito tarefas bimanuais, sem nomes no texto (a Tab. 8 do apêndice é uma tabela de resultados, não de nomes). Real: "pick up the yellow sponge with blue top and put it in the box" (única instrução citada).
- **Objetos:** LIBERO-Object: ketchup, butter, milk, chocolate pudding, basket (cesta). Real: esponja amarela com topo azul, duas esponjas distratoras, caixa. RoboTwin (legenda da Fig. 7): mouse, scale, soap, tea box.
- **Robô real:** Franka Panda com câmeras RealSense frontal e de punho (10 Hz). Tarefa: a da esponja acima. Tentativas: 20 no modo hover (começa a 7,8–11,8 cm acima da esponja) e 20 no modo end-to-end (começa na pose de prontidão das demonstrações). Demonstrações: 23 teleoperadas, 20 de treino e 3 de validação. Um seed por braço. Protocolo de scoring sem cegamento.
- **Modelos/checkpoints testados:** (1) SimVLA, checkpoint liberado (passo 150.000), de YuankaiLuo/SimVLA-LIBERO (Hugging Face). (2) VLA-Adapter-Pro, de VLA-Adapter/LIBERO-Object-Pro (Hugging Face), versão de 2025-09-22 do GitHub OpenHelix-Team/VLA-Adapter. (3) π0.5, ajuste fino stock com LoRA, sem origem de checkpoint detalhada no texto (cita [2]). Câmera de punho: todas as variantes recebem a visão de punho; em L e L+M ela fica cinza até o gripper entrar a 10 cm do alvo. Real: SimVLA com L no passo 3.000 contra SimVLA liberado no passo 1.000.
- **Perturbação aplicada:** Troca de posição: o alvo começa a pelo menos 15 cm do seu spot de treino, enquanto um distrator ocupa esse spot. Jitter da posição inicial: no máximo 2,3 cm. Há 2 spots de treino com 5 classes cada. Limiares das palavras: eixo com |Δ| ≥ 2 cm gera palavra; distância do box > 10 cm gera "far"; dentro de 2 cm em todos os eixos a palavra vira "at the gripper" ou "at the basket". Espelhamento esquerda-direita com probabilidade 0,5 no treino. Recorte de 30 cm (testado também 1,6 m e câmera estática cheia). Teste de palavra errada: o operador circula um distrator. Real: alvo a 4,9 cm ou menos de um grasp treinado.
- **Protocolo:** 400 episódios de teste por checkpoint (10 layouts, estados 10–49); 100 episódios de validação (estados 0–9); 200 in-domain. Limite de 280 passos de controle, com consulta a cada 5 passos. Sementes: S 3, S+M 5, L 3, L+M 5, sem espelhamento 3, recorte 1,6 m 2, câmera estática 3. Treino: 11.430 passos, batch 32, checkpoint final sem seleção. Total de episódios de troca: não informado no texto; somando a linha "Episodes" da Tab. 6 (400 + 1.200 + 2.000 + 1.200 + 2.000 + 1.200 + 800 + 1.200) dá 10.000 (cálculo meu). Teste contrafactual: 200 episódios por checkpoint (190 pontuados). Real: 40 tentativas.
- **Métricas:**
  - Swap success: fração dos 400 episódios em que o predicado de objetivo do LIBERO para o alvo verdadeiro vale dentro de 280 passos.
  - Route replay: o robô agarra ou desce pela primeira vez a até 6 cm do ponto de preensão da demonstração, mantendo-se a mais de 4,5 cm do alvo deslocado.
  - Estágio da falha: reach (route replay; parou entre o spot e o alvo; foi para outro lugar; nunca desceu), grasp (falha no alvo), carry (caiu; não chegou à cesta), release (nunca abriu na cesta; soltou sobre a cesta e falhou; soltou fora da cesta), out of time, grounding failed.
  - Distância ao box: d_box(p_t, B0) = ||max(0, b_min − p_t, p_t − b_max)||_2.
  - Offset: Δ_t = c0* − p_t, com c0* = centro do box durante o reach e ponto de soltura acima da cesta durante o carry.
  - Alinhamento de passo: fração de passos com ≥ 5 mm de movimento que seguem (ou se opõem a) a palavra nomeada.
  - Redirecionamento: episódio conta quando a política levanta primeiro o distrator circulado.
  - Sucesso perto do alvo: sucesso a partir do momento em que a mão está a 6 cm do alvo (harness).
  - Hover: pega com elevação ≥ 3 cm.
  - Sucesso no LIBERO: predicado de objetivo do LIBERO. Sem métrica de erro vetorial de alcance.
- **Estatística:** IC t de 95% para médias de sementes; IC de Wilson de 95% para taxas de checkpoint único; t de Student bilateral com variância agrupada para médias de receitas; Mantel-Haenszel estratificado por task para taxas agrupadas; McNemar exato com intervalos de Newcombe para pares de checkpoints; teste de sinal (p = 0,002) sobre as 10 tasks; permutação por grupo de tasks (p = 0,005) para a concentração de falhas frontais.
- **Resultados principais:**
  - SimVLA liberado: 0,0% de swap, 98,5% in-domain, 90,8% de route replay. S: 0,2%. S+M: 0,4%. L: 12,0% [6,1; 17,9]. L+M: 67,8% [59,9; 75,8] em 5 sementes.
  - Palavra errada no L+M: lifts o distrator primeiro em 81,2% dos episódios; sucesso verdadeiro cai para 0,5%.
  - Harness (alvo a 6 cm): SimVLA liberado 78,2%, L+M 93,5%; VLA-Adapter-Pro 54,8% para 74,2%; π0.5 85,2% para 93,8%.
  - End-to-end com L+M: VLA-Adapter-Pro 48,5% (era 0,0%); π0.5 83,2% (era 19,8%; in-domain 97,0%).
  - Real (Franka): hover com L 40,0% (8/20; IC [21,9; 61,3]) contra 0/20 no stock; end-to-end 15,0% (3/20) contra 0/20.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - Direção: o erro dominante é route replay (90,8% no liberado; 27,5% com L; 10,8% com L+M). Alinhamento com a palavra à esquerda/direita sobe de 68,9% (L) para 81,1% (L+M); frente/trás de 64,3% para 82,4%; passos contra frente/trás caem de 15,3% para 2,9%. Redirecionamento lateral 85,1% contra frente/trás 77,6%. Quatro alvos frontais (ketchup, butter, milk, chocolate pudding) respondem por 259 de 269 falhas de alcance no SimVLA (96%).
  - Câmera: câmera estática cheia dá 28,6% contra 60,7% do recorte de 30 cm (sem espelhamento), diferença de 32,1 pp (IC [+18,9; +45,3]). Redirecionamento: 66,8% com 1,6 m contra 49,5% com 30 cm. Sucesso 63,9% (1,6 m, 2 sementes) contra 60,7% (30 cm). Espelhar no recorte de 30 cm sobe o sucesso de 60,7% para 67,8%.
  - Referencial: o recorte se move com o gripper, e o texto atribui a ele o fechamento do atalho de pixel. Nenhum teste de referencial de base separado, exceto câmera estática.
  - Profundidade: a profundidade calibrada é usada para os boxes 3D (SAM 2 mais profundidade). Não há ablação de profundidade no texto. Em real, o RGB estimado foi usado em episódios 6–20 por erro e depois repetido com profundidade RealSense; o resultado final usa profundidade RealSense.
  - Tamanho: não informado. Não há variação de tamanho de objeto.
  - Memorização: o texto mostra memorização explícita (route replay como assinatura) e o desacoplamento por palavras. Comparação com o original: in-domain do π0.5 L+M 97,0% contra 98,5% do stock (diferença −1,5 pp, IC [−4,9; +1,6]); SimVLA 91,5% contra 98,5%.
- **O que NÃO faz:**
  - Medir direção/forma do erro de alcance: parcialmente. Mede direção do movimento (alinhamento de passos com a palavra) e a categoria do estágio da falha, mas não calcula um vetor ou forma do erro de alcance.
  - Girar a câmera e ver se o erro gira: não. Compara câmera estática cheia com recorte móvel e espelhamento, sem rotação da câmera.
  - Mudar o tamanho do objeto: não.
  - Também não faz: troca física para spot não visto (fica para trabalho futuro); ablação por componente dentro de L; teste de cegamento no real; mesma etapa de passos no real (3.000 contra 1.000).
- **Limitações declaradas:**
  - Detectores de vocabulário aberto (OWLv2) falharam em alvos desordenados (3 cm em 190 de 500 quadros, contra 493 do SAM 2); a marcação do operador no primeiro quadro é necessária. Rel. não recebe marcação.
  - Troca avaliada em 10 layouts fixos com 3–5 sementes do SimVLA e transferências em uma semente.
  - Erros de alcance concentrados em alvos empurrados em direção à câmera da cena.
  - A coleta de movimento lê poses do simulador durante a geração de dados.
  - Em RoboTwin, preensões presas à pose continuam falhando (1,5% contra 61,8% in-domain para SimVLA stock; 29,8% contra 77,4% para π0.5 L+M).
  - Real: 20 tentativas, pouca potência; SimVLA com L no passo 3.000 e stock no passo 1.000; um seed por braço; scoring não cego.
- **Código/dados:** Código do paper: não informado (não há URL no texto). Checkpoints de terceiros citados: https://huggingface.co/YuankaiLuo/SimVLA-LIBERO e https://github.com/OpenHelix-Team/VLA-Adapter (Hugging Face VLA-Adapter/LIBERO-Object-Pro).
- **Trechos de prova:**
  1. "drop from 98.5% and 99.0% in domain to 0.0% and 0.0%"
  2. "Motion data under stock inputs (S+M) reach 0.4% swap success and location inputs on the demonstrations alone (L) reach 12.0%"
  3. "combining them (L+M) jumps to 67.8% (+55.6 pp interaction)"
  4. "comprises ten pick-and-place tasks of the form"
  5. "goal predicate for the true target holds within 280 control steps"
  6. "a scripted controller records 18 minutes of contact-free approaches and carries"
  7. "Counterfactual wrong words redirect the 1.6 m crop in 66.8% of episodes versus 49.5% for the 30 cm crop"
  8. "location inputs succeed in 8 of 20 trials (40.0%, 95% CI [21.9, 61.3])"
  9. "SimVLA with L+M reaches the object in 99.2% of episodes (1,190/1,200)"
  10. "Those four front-displaced targets (ketchup, butter, milk, and chocolate pudding) account for 96% of SimVLA"

---

## 2612.32225 — ShiftBack: Coordinated Spatial and Visual Correction for Imitation-Learned Robot Manipulation
- **Autores e data:** Deng et al. (Xinjian Deng, primeiro autor; autor correspondente Chengyang He; National University of Singapore e Nanyang Technological University); submetido em 19 Dec 2026
- **Pergunta/objetivo:** Sem retreinar uma política de imitação congelada, corrigir a pose inicial do robô e a imagem da câmera de terceira pessoa para que objetos realocados fiquem dentro da distribuição de treino, e medir o ganho de sucesso em layouts fora da distribuição (OOD).
- **Simulador:** benchmarks LIBERO-Pro e LIBERO-Plus (ambos derivados do LIBERO); motor de simulação e versão não informados. Controlador: servo proporcional pela interface de ação da própria política (simulação); comando de movimento único (robô real). Resolução das imagens: 256 px de largura na câmera de terceira pessoa da simulação; 640 px de largura na câmera real.
- **Benchmarks e suítes:** LIBERO-Pro, quatro suítes de realocação (object, spatial, goal, long; 10 tarefas cada) para OOD; as quatro suítes padrão do LIBERO para retenção em ID; LIBERO-Plus [22] para perturbações de fundo e iluminação (600 episódios pareados).
- **Tasks exatas:** o texto não lista os nomes ou as instruções em inglês das 40 tasks das suítes LIBERO-Pro. Tasks citadas por nome: na suíte object, as tarefas com look-alike, "ketchup and barbecue sauce, pudding and ketchup"; na spatial, "spatial tasks 1, 7 and 9" (melhoram de 12/4/0 para 86/66/80); nas suítes long, duas tarefas melhoram (52 para 98%, 0 para 36%), sem nome. Na tarefa real, a instrução de treino é "put the tape on the plate" (Seção VI-A1).
- **Objetos:** simulação: objetos de LIBERO com look-alikes (ketchup, barbecue sauce, pudding), pratos, gavetas, fogões e tigela ("the bowl on the stove", em LIBERO-Plus). Real: fita adesiva (tape, 1.6 cm de altura), bandeja preta ("plate", 21 cm de distância), caneca, escova e bloco de madeira (distratores).
- **Robô real:** Franka FR3 com pinça de dois dedos; câmera RGB de terceira pessoa fixa à frente da mesa; câmera de punho. Tarefa: "put the tape on the plate". Layouts: demonstrado; fita e escova trocadas (fita movida de 7 a 14 cm, média de 10.6 cm pelo localizador); bandeja movida 8.8 cm. Tentativas: 10 por condição e por método. Demonstrações: 40 em um único layout.
- **Modelos/checkpoints testados:** π0.5 congelado, checkpoint LIBERO liberado (e π0.5 ajustado às demonstrações reais); π0 [5, 6] e OpenVLA-OFT [25] com checkpoints liberados; política de difusão [26] e ACT [27] treinadas do zero por suíte. Localizador: OWLv2 [24] ajustado nos primeiros quadros das demonstrações (simulação) e sem ajuste (real); Qwen3-VL-32B zero-shot [28] como controle. Câmera de punho: sim, mas a imagem do punho não é alterada. Câmera de terceira pessoa: fixa e calibrada.
- **Perturbação aplicada:** realocação do objeto e da superfície de colocação de 27 cm a 60 cm nas suítes LIBERO-Pro (troca de regiões iniciais); em profundidade, 7 a 35 cm; lateral, 7 a 28 cm (Figura 6a); rotação do objeto de 45° e 90° em torno do eixo vertical; altura do objeto com uma ou três caixas, elevando o ponto de pegada em 1.9 cm e 5.6 cm; erro de calibração da câmera: distância focal −10%, +5% e +10%, guinada de 2° e 5°; ruído gaussiano nos pixels detectados, com σ = 4 px (≈ 2 cm) e σ = 32 px (≈ 16 cm) citados no texto, além de 8 e 16 px intermediários.
- **Protocolo:** protocolo oficial com 50 estados iniciais por tarefa, 500 episódios por suíte e 2000 pares (frozen e com ShiftBack, pareados). Retenção em ID com três sementes de política. Robustez de sementes com 10 estados iniciais por tarefa e 3 sementes de ruído. Ablações: 10 estados iniciais por tarefa, primeira semente. Limite de passos: não informado. Real: 10 tentativas por condição e método (60 no total). Localizador: τ = 4 cm fixo em todos os experimentos.
- **Métricas:**
  - Taxa de sucesso (oficial, LIBERO; no robô, "a trial counts as a success when the tape rests on the tray").
  - Ganhos e perdas: episódios discordantes entre frozen e wrapped (gained = frozen falha e wrapped acerta; lost = o contrário).
  - Erro de deslocamento (Eq. 3): Δ = Π_{g,z}^{-1}(u_live) − Π_{g,z}^{-1}(u_demo), com z a altura de pegada demonstrada.
  - Limiar mínimo (Eq. 4): Δ ← 0 e δu ← 0 se ‖Δ_xy‖ < τ.
  - Deslocamento de pixel δu = u_live − u_demo.
  - Retenção: taxa de sucesso nas suítes padrão (ID).
- **Estatística:** teste binomial exato sobre os pares discordantes; intervalo de 95% por bootstrap agrupado por tarefa; teste exato de Fisher para o robô real (Tabela IV). Três sementes com média ± desvio (o texto não define o desvio nem o número de graus de liberdade). Não há correção para múltiplas comparações reportada.
- **Resultados principais:**
  1. LIBERO-Pro, π0.5 congelado contra π0.5 + ShiftBack (Tabela I, n = 500 por suíte): object 16.2 → 74.0; spatial 46.2 → 69.6; goal 33.8 → 49.8; long 7.4 → 16.8. Ganhos/perdas: 291/2, 132/15, 94/14, 56/9 (p = 10⁻⁸⁴ em object).
  2. Retenção em ID (Tabela I): object 98.7 → 97.7; spatial 99.7 → 99.3; goal 98.7 → 98.7; long 92.0 → 92.7.
  3. Ablação (Tabela II, object, oráculo de deslocamento): nenhuma correção 17%; só a pose inicial 66%; pose inicial e imagem 78%; com pontos detectados, 76%.
  4. Robô real (Tabela IV): layout demonstrado 5/10 → 7/10 (p = 0.65); fita trocada 1/10 → 7/10 (p = 0.020); bandeja movida 0/10 → 7/10 (p = 0.003).
  5. Outras políticas (Tabela III), object: π0 0 → 27 ± 3%; OpenVLA-OFT 0 → 32%; difusão do zero 0 → 10 ± 1%; ACT do zero 0 → 15%. Com ganhos/perdas: π0 80/0 em object; difusão do zero com 139 episódios de relocação ganhos e nenhum perdido, segundo o texto (o total não é separado por suíte).
  6. Rotação (Seção V-E): com 45°, política congelada 47 → 38%; com ShiftBack 62%. Com 90°, de 99 → 74% (congelada); ShiftBack deixa em 73%.
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - *Direção do erro:* o erro do deslocamento é quantificado: o viés por altura é h·d/(H − z_g) ao longo da linha de visada da câmera. Com 5.6 cm de altura, a pose inicial é deslocada em 9.9 cm e o sucesso cai de 38 para 22% (p = 0.02), "mostly through failures at release" (Seção V-E). Também quantificado: erro de imagem de até 58 px nos cantos do espaço de trabalho simulado.
  - *Câmera:* a câmera de terceira pessoa deve permanecer na pose calibrada; mudança de ponto de vista está fora do escopo (Seção VII). Testes de calibração (focal de +5, +10 e −10%; guinada de 2° e 5°) reduzem o sucesso de object em no máximo 9 pontos (76 → 67 com guinada de 5°); spatial fica entre 63 e 69 contra 65.
  - *Referencial:* o estado é expresso no referencial demonstrado. A política π0.5 não lê o estado; as de treino do zero leem, por isso o estado também é deslocado (decisão de projeto iii).
  - *Profundidade:* com 21 cm de deslocamento em profundidade, a política congelada retém 35 e 19 (valores que o texto não separa claramente por direção). A correção decai com a distância (ver V-D2), mesmo com o deslocamento exato, porque a imagem deslocada move todos os outros objetos.
  - *Tamanho:* não variado como fator. A altura da peça (1.6 cm de fita; 1.9 e 5.6 cm com caixas) é a única variável de tamanho vertical.
  - *Memorização:* o paper cita memorização de caminho (AFI) e de aparência do braço. O texto afirma que as políticas de difusão e ACT treinadas do zero falham em "complete pick-and-place motions at the wrong place", o que "suggests that they have memorised more than the object’s position". Não há teste dedicado de memorização além das ablações.
- **O que NÃO faz:**
  - Medir direção ou forma do erro de alcance: parcialmente. Mede o viés do deslocamento estimado (cm, pixels) e a distância do erro da imagem, mas não mede a direção ou a forma do erro de alcance da política.
  - Girar a câmera e ver se o erro gira: não. A calibração com guinada de 2° e 5° altera a matriz usada na elevação do ponto, não gira a câmera física nem a cena.
  - Mudar o tamanho do objeto: não. Altera a posição (horizontal e profundidade), a rotação em torno do eixo vertical e a altura do objeto, mas não a escala.
- **Limitações declaradas:** a câmera de terceira pessoa precisa permanecer na pose calibrada; a mudança de ponto de vista está fora do escopo. A correção ocorre só no início de cada etapa do gripper, então em long apenas duas de dez tarefas melhoram e oito ficam perto de zero mesmo com deslocamento exato. A localização de alvos é um desafio, sobretudo com objetos parecidos e instruções relacionais. Se o detector escolher o objeto errado, o limiar não separa erro de localização de mudança real do layout. O experimento real tem apenas uma tarefa, três layouts e dez tentativas por condição. Rotação e altura são limitadas (Seção V-E). Trabalhos futuros: rotação de objetos e translações verticais.
- **Código/dados:** https://github.com/ThoughtToTorque/ShiftBack (código e vídeos). Os benchmarks e as políticas congeladas são públicos, segundo o texto.
- **Trechos de prova:**
  1. "ShiftBack substantially improves the OOD success rates of frozen π0.5 from 16/46/34/7 % to 74/70/50/17 % with no measurable loss on ID layouts" (Abstract)
  2. "On a real Franka robot, ShiftBack increases successful trials from 1/10 to 7/10 under object relocation" (Abstract)
  3. "Once the object is grasped, the same procedure is applied to the placement destination." (Abstract)
  4. "gained and lost are the discordant pairs, p is the exact binomial test on them" (Seção V-B, texto após a Tabela I)
  5. "The frozen π0.5 absorbs 7 cm (93 and 98 against 99)" (Seção V-D2)
  6. "Moving the start pose to the detected object, as ReGuide does [16]" (Seção V-C2)
  7. "A focal length wrong by +5, +10 and −10 % leaves object at 76, 71 and 69 against 76" (Seção V-D3)
  8. "Their remaining failures are complete pick-and-place motions at the wrong place" (Seção V-F2)

- **Problemas encontrados na extração:**
  - Seção V-F2 diz que o OpenVLA-OFT ganha "nothing on goal", mas a Tabela III mostra 1 → 3 (2 ganhos e 0 perdas). A diferença é pequena e pode ser ruído, mas o texto não a reconhece.
  - Frozen π0.5 no object: 16.2% (Tabela I, n = 500) contra 17.3 ± 1.5% (três sementes de 10 estados). São protocolos diferentes; o texto não cruza esses valores.
  - Texto (V-C1) diz "neither 45/38 (pick-side correction kept in all four)"; a Tabela II dá 45/38 para o caso "OWLv2 ft, grasp point only" e 45/35 para "none". O valor de goal "none" é 35, não 38. A palavra "neither" refere-se ao lado de colocação, então é uma ambiguidade de rótulo, não um erro numérico.
  - Abstract e Introdução dizem "16/46/34/7 %" (frozen) e "74/70/50/17 %" (ShiftBack), consistentes com a Tabela I.

---

## 2612.32277 — Instruction Following or Behavior Selection? An Empirical Study of π0.5 on LIBERO
- **Autores e data:** Elseiagy et al. (Mohammed Elseiagy; Wenchao Li; Boston University); submetido em 19 Dez 2026
- **Pergunta/objetivo:** Verificar se a fraqueza de π0.5 ajustado no LIBERO em seguir instruções alteradas é específica da linguagem ou reflete uma limitação mais ampla da política em selecionar e executar tarefas aprendidas.
- **Simulador:** LIBERO (sobre robosuite e MuJoCo), versão não informada. Controlador: servidor de política openpi com o checkpoint pi05_libero; o robô é o braço Franka Panda padrão do LIBERO. Resolução das imagens: as duas câmeras são giradas 180° e redimensionadas com padding para 224×224.
- **Benchmarks e suítes:** LIBERO-Spatial, LIBERO-Object (chamada de "grocery"), LIBERO-Goal (chamada de "kitchen") e LIBERO-10 (LIBERO-Long). LIBERO-90 usado só como fonte de tarefas nunca treinadas (E1). Instruções novas do LangGap [27] (59 tarefas, B1). Não há suíte própria; as comparações com LangGap, LIBERO-CF, LIBERO-PRO e LIBERO-MAX são de resultados publicados.
- **Tasks exatas:** O paper lista todas as tarefas de treino (Tab. 5, Apêndice I) e as tarefas de LangGap (Tab. 13) e LIBERO-90 (Tab. 14). Listadas abaixo, em inglês como no paper.
  - Treino, 40 tarefas (Tab. 5). Kitchen (LIBERO-Goal), 10 tarefas, 1 cena:
    1. open the middle drawer of the cabinet
    2. put the bowl on the stove
    3. put the wine bottle on top of the cabinet
    4. open the top drawer and put the bowl inside
    5. put the bowl on top of the cabinet
    6. push the plate to the front of the stove
    7. put the cream cheese in the bowl
    8. turn on the stove
    9. put the bowl on the plate
    10. put the wine bottle on the rack
  - Treino, spatial (LIBERO-Spatial), 10 tarefas, 9 arranjos:
    1. pick up the black bowl between the plate and the ramekin and place it on the plate
    2. pick up the black bowl next to the ramekin and place it on the plate
    3. pick up the black bowl from table center and place it on the plate
    4. pick up the black bowl on the cookie box and place it on the plate
    5. pick up the black bowl in the top drawer of the wooden cabinet and place it on the plate
    6. pick up the black bowl on the ramekin and place it on the plate
    7. pick up the black bowl next to the cookie box and place it on the plate
    8. pick up the black bowl on the stove and place it on the plate
    9. pick up the black bowl next to the plate and place it on the plate
    10. pick up the black bowl on the wooden cabinet and place it on the plate
  - Treino, grocery (LIBERO-Object), 10 tarefas, 1 cena cada:
    1. pick up the alphabet soup and place it in the basket
    2. pick up the cream cheese and place it in the basket
    3. pick up the salad dressing and place it in the basket
    4. pick up the bbq sauce and place it in the basket
    5. pick up the ketchup and place it in the basket
    6. pick up the tomato sauce and place it in the basket
    7. pick up the butter and place it in the basket
    8. pick up the milk and place it in the basket
    9. pick up the chocolate pudding and place it in the basket
    10. pick up the orange juice and place it in the basket
  - Treino, LIBERO-10 (9 salas), 10 tarefas:
    1. put both the alphabet soup and the tomato sauce in the basket
    2. put both the cream cheese box and the butter in the basket
    3. turn on the stove and put the moka pot on it
    4. put the black bowl in the bottom drawer of the cabinet and close it
    5. put the white mug on the left plate and put the yellow and white mug on the right plate
    6. pick up the book and place it in the back compartment of the caddy
    7. put the white mug on the plate and put the chocolate pudding to the right of the plate
    8. put both the alphabet soup and the cream cheese box in the basket
    9. put both moka pots on the stove
    10. put the yellow and white mug in the microwave and close it
  - LangGap, 59 instruções novas em cenas treinadas (Tab. 13). Kitchen (9): put the wine bottle on the stove; put the cream cheese on the stove; put the cream cheese on top of the cabinet; put the wine bottle on the plate; put the cream cheese on the plate; open the top drawer and put the cream cheese inside; open the bottom drawer of the cabinet; put the bowl in front of the stove; put the wine bottle in front of the stove. Grocery (22): Pick the salad dressing / Pick the cream cheese (cena 0); Pick the alphabet soup / Pick the butter (cena 1); Pick the milk / Pick the tomato sauce (cena 2); Pick the ketchup / Pick the chocolate pudding (cena 3); Pick the bbq sauce / Pick the milk (cena 4); Pick the bbq sauce / Pick the orange juice (cena 5); Pick the ketchup / Pick the tomato sauce (cena 6); Pick the butter / Pick the cream cheese (cena 7); Pick the orange juice / Pick the bbq sauce / Pick the ketchup (cena 8); Pick the chocolate pudding / Pick the butter / Pick the salad dressing (cena 9), todas com "and place it in the basket". Spatial (28): place in words (5) pick up the black bowl on the right of the ramekin and place it on the plate; ...on the right of the plate and place it on the plate; ...on top of the wooden cabinet and place it on the plate (duas cenas); ...next to the ramekin and place it on the plate. Target (12): pick up the black bowl between the plate and the ramekin and place it on the stove / ...on the cabinet; pick up the black bowl from the middle of the table and place it on the stove / ...on the ramekin; pick up the black bowl on the cookie box and place it on the stove / ...on the cabinet; pick up the black bowl on the stove and place it on the cabinet / ...on the ramekin; pick up the black bowl next to the plate and place it on the stove / ...on the cabinet; pick up the black bowl on the wooden cabinet and place it on the stove / ...on the ramekin. Object (8): pick up the ramekin and place it on the plate / stove / cabinet / cookie box; pick up the cookie box and place it on the plate / stove / cabinet / ramekin. Drawer (3): open the top drawer of the cabinet; open the middle drawer of the cabinet; open the bottom drawer of the cabinet.
  - LIBERO-90, 27 tarefas (E1, Tab. 14). Cenas treinadas (10): put the moka pot on the stove; turn on the stove; put the black bowl on top of the cabinet; put the wine bottle on the wine rack; pick up the ketchup and put it in the basket; pick up the alphabet soup and put it in the basket; pick up the milk and put it in the basket; put the red mug on the left plate; put the red mug on the plate; pick up the book and place it in the front compartment of the caddy. Cenas novas (17): close the top drawer of the cabinet; put the black bowl in the top drawer of the cabinet; open the top drawer of the cabinet; put the black bowl on the plate; put the black bowl on top of the cabinet; put the black bowl at the front on the plate; put the ketchup in the top drawer of the cabinet; put the white bowl on the plate; put the white bowl on top of the cabinet; turn on the stove; pick up the alphabet soup and put it in the tray; pick up the ketchup and put it in the tray; pick up the chocolate pudding and put it in the tray; pick up the salad dressing and put it in the tray; pick up the book and place it in the front compartment of the caddy (study 3).  - Reescritas (B3, 20 tarefas x 5) e instruções com objeto ausente (B5, 28 tarefas) estão no Apêndice O (Tab. 11 e 12).
- **Objetos:** Cozinha: bowl, plate, stove, cabinet top, rack, top drawer, cream cheese, wine bottle. Grocery: alphabet soup, cream cheese, salad dressing, bbq sauce, ketchup, tomato sauce, butter, milk, chocolate pudding, orange juice, basket. Spatial: black bowl, plate, ramekin, cookie box, wooden cabinet, stove. LIBERO-10: moka pot, mugs, book, caddy, microwave, tray.
- **Robô real:** não há. Todo o estudo é em simulação ("exclusively in simulation").
- **Modelos/checkpoints testados:** pi05_libero, checkpoint do openpi (fine-tuned de π0.5 base, 30.000 passos nas quatro suítes LIBERO, segundo o Apêndice A). Não há outros checkpoints próprios. Comparações: LeRobot π0.5 LIBERO checkpoint (no LangGap, só nos números publicados), SmolVLA (só na related work). Câmera de punho: sim, todas as condições usam câmera fixa de cena e câmera de punho; os testes de câmera de punho ocultada (C5) reduzem o sucesso a 2,0%.
- **Perturbação aplicada:**
  - C1: objeto movido 5, 10, 15 ou 20 cm em uma de 24 direções, mantendo pelo menos 7 cm de outros objetos.
  - C2: objeto trocado com o vizinho mais próximo.
  - C3: objeto removido.
  - C4: objeto teleportado 10 cm durante o alcance, quando a mão chega a 20 cm (cedo) ou 10 cm (tarde) do objeto.
  - E2: objeto pintado de vermelho; luzes escaladas para 0,35 da intensidade; câmera de cena movida 5 cm para o lado ou girada 5° em torno do eixo vertical.
  - E3: mesa branca, escura ou azul.
  - E4: cena inteira movida 10 cm (para um lado, para o outro, ou mais longe do robô).
  - E5: cores de alvo, outros objetos ou tigela/prato trocados.
  - H1: instrução trocada no meio da execução, no passo 25 ou 60.
  - H2: pinça forçada a abrir por 15 passos depois que o objeto é levantado 4 cm.
  - H3: juntas do braço movidas ±0,15 rad (8,6°) ou ±0,3 rad (17,2°) antes do início.
  - H4: massa e inércia do objeto multiplicadas por 3, ou atrito de deslizamento multiplicado por 0,3.
  - C5: imagens de uma câmera mascaradas na atenção.
  - B1, B3, B5: instruções do LangGap, reescritas e com objeto ausente.
  - D1: todos os outros objetos móveis removidos.
  - D2: início a partir de momentos de execuções bem-sucedidas: 12 passos antes da primeira pega, 10 depois, ou com o objeto sobre o alvo.
  - D3: tarefas de duas partes dadas uma parte de cada vez.
- **Protocolo:** 24 experimentos em simulação e 4 análises offline; 10.059 episódios rodados (de 10.190 células planejadas; 131 não montadas). Execuções por setup: 5, 10 ou 20 (a maioria tem 10 execuções por tarefa; 5 em vários testes, como E2 a E4 e H2 a H4). Sem treino próprio, logo sem sementes de treino; as posições iniciais são semeadas por CRC32 de "chave da tarefa/índice do episódio". Limite de passos: 300 (LIBERO-Goal, Object e Spatial), 520 (LIBERO-10), 400 (LIBERO-90). O ruído do amostrador de flow matching não é semeado: em 400 repetições da mesma condição, 8 resultados mudaram.
- **Métricas:**
  - Sucesso: "A run is a success when the simulator's goal check for the instructed task holds within the step limit" (predicado de objetivo do LIBERO).
  - Primeira pega (first grasp): primeiro objeto para o qual o teste de pega do LIBERO vale enquanto toca a pinça.
  - Alcance: a mão chega a 5 cm do lugar.
  - Outra tarefa treinada: o objetivo de outra tarefa da mesma suíte vale no final do episódio.
  - Fechamento da pinça: pontos em que o comando passa de aberto para fechado.
  - Ângulo de direção (A3): ângulo entre a soma das translações dos 5 passos executados (média sobre amostras) sob o prompt verdadeiro e sob a mudança.
  - Sondas lineares (F1): acurácia de regressão logística multinomial por camada.
  - Movimento por patching (F2): fração de deslocamento da ação na direção da ação B, projetada na reta entre A e B.
  - Atenção (F3): soma da atenção por grupo de tokens, média sobre cabeças, passos de ação, amostras e camadas.
  - Rótulos de falha: não são usados (o paper diz que a regra do código difere do plano).
- **Estatística:** Intervalo de Wilson 95% para taxas; teste exato de McNemar pareado com cada condição e a linha de base do mesmo início; intervalos por reamostragem de tarefas (2.000 sorteios, percentil); Fisher exato (p = 0,064) em um caso de comparação entre cenas.
- **Resultados principais:**
  - Sem instrução: sucesso de 67–74% nas cenas de uma tarefa e 10% na cozinha (A1; na cozinha, 84 de 90 execuções completam outra tarefa de cozinha).
  - Instruções novas (LangGap): 19,8% (117/590); em 373 de 473 falhas (78,9%) outra tarefa treinada da cena foi completada (B1).
  - Troca de objetos: em grocery, 51% das primeiras pegas são do objeto trazido pela troca e 40% do objeto da instrução; na cozinha, 71,2% são do objeto da instrução (C2).
  - Distância (grocery, C1): sucesso de 91,0%, 77,0%, 58,0% e 31,0% para 5, 10, 15 e 20 cm.
  - Lugar da pega (B1, grocery): 79 de 80 instruções novas com o objeto em seu lugar de pega; 0 de 140 fora dele.
  - Análise interna (F2, F3): trocar os tokens de imagem move a ação 78% em direção à outra instrução, trocar os de palavra só 18%; 3,8% da atenção da ação vai às palavras.
  - Análise interna: a ação recebe 78% do deslocamento ao trocar tokens de imagem, mas só 18% ao trocar tokens de palavras (F2); 3,8% da atenção vai às palavras, em média (F3).
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - Direção do erro: após um movimento tardio do objeto, o fechamento da pinça ocorre mais perto do lugar antigo em 113 de 127 execuções com fechamento (89%) (C4). Movimento cedo: 48,9% (grocery: 7/50). Na análise A3, o ângulo de direção muda 10,8–35,6° quando as palavras mudam no início, e 3,4–13,2° depois; quando a imagem muda, 14,7–99,2° depois.
  - Câmera: com câmera de cena movida 5 cm ou girada 5°, o sucesso é 96% e 97% (sem perda mensurável). Com câmera de cena escondida, 57,0% (114/200); com câmera de punho escondida, 2,0% (4/200).
  - Referencial: mover a cena inteira 10 cm cai para 64% (lado +y), 73% (lado −y) e 79% (mais longe); na cozinha, 50%, 65% e 72,5%. O paper diz que as posições aprendidas estão em parte presas ao referencial do robô ou à imagem fixa.
  - Profundidade: não há experimento de profundidade. O paper só altera a posição no plano e a altura de partida (D2 e H3).
  - Tamanho: não há experimento de tamanho do objeto; testa massa, atrito e cor.
  - Memorização: com o objeto da instrução removido (C3), o sucesso é 0,0% (0/280), e a pinça fecha no lugar vazio em 11,2–33,0% das execuções. Com as juntas do braço movidas ±0,3 rad, o sucesso cai para 53% (H3). Com o objeto movido de 10 para 20 cm, cai de 77% para 31% em grocery (C1).
- **O que NÃO faz:**
  - Medir direção/forma do erro de alcance: parcialmente. Mede direção do movimento (A3, ângulos) e a posição do fechamento da pinça (C4), mas não calcula um vetor de erro de alcance nem sua forma.
  - Girar a câmera e ver se o erro gira: não. Gira a câmera de cena 5° (E2), mas só mede sucesso, sem verificar se o erro de alcance gira junto com a câmera.
  - Mudar o tamanho do objeto: não.
  - Também não faz: profundidade; robô real; checkpoints ou dados de treino alterados (o paper diz que a explicação ligada aos dados de treino é uma hipótese não testada).
- **Limitações declaradas:**
  - Escopo: um checkpoint, só simulação LIBERO, pode não generalizar para outros checkpoints, dados ou robôs reais.
  - Poder estatístico: a maioria das condições tem 5 ou 10 execuções por tarefa.
  - Deslocamentos limitados a 20 cm antes e 10 cm durante a execução.
  - Análise de locais de pega confundida: cada objeto é pego em só uma cena de treino.
  - Trocas de instrução só na cozinha, em dois passos, entre tarefas treinadas.
  - Explicações causais não verificadas: não houve retreino com variações dos dados.
  - Testes de movimento fora da distribuição (D2, H3, H4, C5; seção E.5) combinam condições nunca vistas ou não observáveis.
  - Limites de passos e posições iniciais diferem do openpi (posições semeadas aleatoriamente, não as salvas do LIBERO, exceto E1).
  - Falhas nos registros: 52 execuções de D1 movem a tigela; 6 de D3 começam com canecas diferentes; D3 não guarda o tamanho do episódio; H1 não guarda quando a primeira tarefa termina.
  - A atenção (F3) mostra onde ela vai, não o que causa.
- **Código/dados:** https://github.com/BU-DEPEND-Lab/pi05-capability-map (código em vla_lab/diag/, registros por episódio e relatórios offline); página: https://bu-depend-lab.github.io/pi05-capability-map/. Checkpoint de origem: openpi pi05_libero [42], sem URL direta no texto.
- **Trechos de prova:**
  1. "The success rate is 20%, and in 79% of the failed"
  2. "versus 0 of 140 elsewhere"
  3. "causes the policy to grasp the milk in 10 of"
  4. "moves the action 78% of the way to that instruction"
  5. "The policy completes the new task in 24% of runs after the early switch"
  6. "In the grocery scenes, the gripper reaches a moved object"
  7. "Without the wrist camera the policy almost never"
  8. "Its vision-only evaluation of π0.5 (language removed) gives 68.2, 56.6, 10.2 and"
  9. "Across all 18 layers, 33% goes to image tokens"
  10. "Once it has selected a task, it rarely changes it during"

---

## 2612.35085 — Self-Fulfilling Views: Robot Policies Act Where They Look, Not on What They See
- **Autores e data:** Wang et al. (Chongyi Wang; Shanghai University); submetido em 21 Dez 2026
- **Pergunta/objetivo:** Verificar se políticas que escolhem onde olhar (zoom de RVT-2, SAM2Act e câmera de See2Act) copiam a própria previsão em vez de verificar a identidade do objeto, e se o treino com conflito de âncora quebra esse atalho sem prejudicar a tarefa.
- **Simulador:** RLBench (para RVT-2 e SAM2Act, tarefas de lâmpada, botões, groceries, shape sorter e square peg) e Ravens (para See2Act, place-red-in-green). Versões não informadas. Controladores: RVT-2 (Goyal et al., 2024) com e sem conflito; SAM2Act (Fang et al., 2025), variante liberada sem memória, com encoder SAM2.1 pré-treinado; See2Act (Wang et al., 2026a). Resolução das imagens: não informado (o zoom virtual cobre cerca de 25 cm da nuvem de pontos renderizada em 4×).
- **Benchmarks e suítes:** RLBench (cinco tarefas de RVT-2: light bulb, push buttons, groceries in cupboard, shape sorter, square peg); tarefa de botões com swap; Ravens place-red-in-green para See2Act. Tarefas padrão com 25 resets oficiais por tarefa (Apêndice B).
- **Tasks exatas:** RVT-2: "light bulb", "push buttons", "groceries in cupboard", "shape sorter", "square peg" (nomes RLBench, com 100 demonstrações cada). Botões: "Each push_buttons layout asks for the maroon button among three". See2Act: "place-red-in-green" (Ravens). Real: "A Unitree G1-D uses its right arm and Dex1 gripper to put a red block in a box while leaving a blue distractor on the table." O texto não dá o enunciado de instrução do RLBench em inglês além desses nomes.
- **Objetos:** Lâmpada: duas lâmpadas (bulbs) de cores distintas ou parecidas (target e distrator). Botões: botão marrom entre três; botões trocados com a base. Groceries: itens do armário. Shape sorter e square peg. Ravens: bloco vermelho, bowl verde e oito distratores. Real: bloco vermelho (alvo), bloco azul (distrator), caixa.
- **Robô real:** Unitree G1-D com braço direito e pinça Dex1; câmera externa fixa RealSense D435 RGB-D. Câmera de punho: não informado para o G1-D (o texto fala em câmera de punho só nas simulações do RVT-2). Tarefa: colocar o bloco vermelho na caixa. Tentativas: 20 na abertura (19 de 20 com o zoom antigo; 20 com re-mira); 10 pares de posição × 2 direções por condição (Tab. 13); e um teste de foto de três sementes com 53 pares RGB-D por semente nas duas direções (318 por semente).
- **Modelos/checkpoints testados:** RVT-2 (default e três sementes; variantes com conflito dirigido, jitter ±10 e ±15 cm, jitter restrito por fase, offsets só no fechamento); SAM2Act (variante liberada sem memória); See2Act (released policy e versões retargeted, três sementes); no G1-D, RVT-2 ajustado a partir do checkpoint liberado (39 demonstrações teleoperadas). Câmera de punho: RVT-2 usa câmera de punho (Fig. 7, Tab. 9); no See2Act o texto não diz.
- **Perturbação aplicada:**
  - Jitter padrão do zoom: ±5 cm por eixo; ±10 e ±15 cm no treino (amplo).
  - Conflito dirigido: o zoom de treino é desviado para o distrator (dose alta 22,62% e baixa 11,21% das amostras de abordagem); probabilidade 0,25 no G1-D.
  - Jitter restrito por fase: ±10 cm em 390 passos (4 passos da ação).
  - Swap de lâmpadas ou de botões depois da localização do zoom (âncora antiga).
  - See2Act: câmera redirecionada para o distrator em 5,2% das amostras de pega (t ≤ 0,20); âncora de câmera a 6 cm de cada lado do ponto médio entre os blocos (18 cm de distância).
  - G1-D: bloco vermelho e azul trocados entre o localizador e o movimento do braço (com 20 mm de altura de plano).
- **Protocolo:** RVT-2: 23.100 atualizações LAMB, batch 192, lr 0,0024; três sementes para jitter padrão e conflito dirigido, duas para ±10 cm amplo e restrito por fase, uma para os braços de offset no fechamento. See2Act: 60.000 atualizações, batch 50, 100 cenas de treino e 20 de validação por semente; 50 rodadas de refinamento. G1-D: 1.680 atualizações AdamW, batch 4, 39 demonstrações (10 de desenvolvimento). Testes de troca: 120 layouts por checkpoint (botões), 120 layouts (lâmpadas), 160 layouts novos (previsão de break-even), 94 layouts por semente (See2Act). Total de execuções: 480 no swap de botões (4 checkpoints × 120); 360 no See2Act com 5 rodadas restantes (3 sementes × 120); 240 em cenários de cor próxima (4.1 e 5.4). Total geral de execuções não informado.
- **Métricas:**
  - Âncora (anchor): ponto do zoom escolhido pela previsão grossa. Escolha correta: a etapa fina escolhe o objeto indicado pela âncora.
  - Correção R: fração de W âncoras erradas que a etapa fina corrige (escolhe o alvo). Falso switch F: fração de C âncoras certas que a etapa fina redireciona para o distrator. Corrigir supera copiar quando W·R > C·F (Eq. 1). Ponto de equilíbrio: F/(R+F).
  - Recuperação de stale (stale-step recovery): planos corretos com a âncora antiga de antes do swap.
  - Efeito de mão (hand effect): aumento na escolha do distrator quando a mão se move de mesa vazia para o bloco.
  - Primeira pega após erro (first grasp after error): pega correta depois dos próprios alcances errados.
  - Tarefas concluídas (completions), e sucesso de tarefa.
  - G1-D: plano em vermelho = ponto de pega a até 30 mm do centro vermelho estimado e mais perto do vermelho que do azul; medido em altura de 20 mm sobre a mesa ajustada. Correção no G1-D = redução da distância 3D ao vermelho em relação à âncora.
  - Precisão (Tab. 4): erro mediano xy (mm) e ângulo (°) em observação fixa.
- **Estatística:** Intervalos pareados de 95% por reamostragem de 10.000 layouts; intervalos binomiais exatos para proporções de borda; testes exatos bilaterais pareados (sinal, por layout; 210 inversões de sinal no G1-D); Spearman ρ entre conflito de treino e recuperação (0,90–0,97 por tarefa; 0,875 agrupado); bootstrap estratificado por tarefa (Tab. 2); p = 0,0039 para as colocações do G1-D (teste pareado).
- **Resultados principais:**
  - G1-D: com conflito dirigido, as colocações do vermelho sobem de 4 para 19 de 20 (p = 0,0039); com a âncora antiga, a pinça desce para o azul em 19 de 20 tentativas padrão (Fig. 1 e 4).
  - Botões (RVT-2): a primeira pressão correta sai de 0 (três sementes padrão) para 116, 101 e 106 de 120 com conflito dirigido (+96,7, +84,2 e +88,3 pp).
  - See2Act com cinco rodadas restantes: erros de primeira pega de 78 para 4 em 360 tentativas (abstract); pegas corretas 282 → 356 de 360.
  - RVT-2 na abordagem de lâmpadas: corrige 0 (padrão), 176 (dose baixa) e 318 (dose alta) de 320 âncoras erradas; falsos switches 1, 2 e 1 de 320 corretas.
  - Break-even: previsão de 38,4% de âncoras erradas e estimativa de 37,7% [35,6; 39,7] em 160 layouts novos.
  - Em cores parecidas, uma política treinada completa 23 tarefas a menos do que a padrão (e 23 a mais com cores distintas) (Seção 5.4).
- **O que diz sobre direção do erro, câmera, referencial, profundidade, tamanho ou memorização:**
  - Direção: com o zoom antigo (âncora de antes do swap), as 480 execuções de botões (4 checkpoints × 120 layouts) apertam o distrator primeiro. Para SAM2Act, a abordagem se desloca uma mediana de 11,13 cm [10,95; 11,65] ao longo do vetor de T para D, com âncoras a apenas 1,82 cm [1,50; 2,28] uma da outra. Com a câmera de See2Act virada para o azul, o plano se desloca 3,6 cm [3,2; 3,9] na direção do azul (política liberada).
  - Câmera: no swap, RVT-2 mantém o zoom antigo; com a câmera de See2Act redirecionada, o plano muda de 31 para 224 de 282 pegas corretas (+68,4 pp [61; 75]). Com a mão em mesa vazia, o alvo é escolhido em todos os 205 casos; com a mão sobre o distrator, todas as escolhas se invertem. Trocar só a visão de punho sobe as escolhas do distrator a 72 de 205 (jitter ±10 cm, semente 1); trocar todas as quatro visões chega a 191.
  - Referencial: os rótulos são em coordenadas do mundo; no See2Act, a pega é mantida no mundo e reexpressa no quadro da câmera nova.
  - Profundidade: não há ablação de profundidade. Entradas: nuvens de pontos RGB-D (RVT-2, See2Act, G1-D).
  - Tamanho: não informado; não há variação de tamanho de objeto. Apenas cores, posições e câmeras são alteradas.
  - Memorização: a cópia da âncora é medida pelo re-mira (re-aiming) e pelo conflito de âncora; com jitter padrão, nenhuma das 674 âncoras de primeira aproximação nos quadros de demonstração de lâmpada fica mais perto do distrator (Apêndice C).
- **O que NÃO faz:**
  - Medir direção/forma do erro de alcance: parcialmente. Mede deslocamento ao longo do vetor T→D e distância em cm, mas não caracteriza a forma do erro de alcance em um campo vetorial.
  - Girar a câmera e ver se o erro gira: não. Move a câmera de See2Act mantendo a pega fixa no mundo; mede se a escolha segue o alvo ou o distrator, não se o erro gira junto com a câmera.
  - Mudar o tamanho do objeto: não.
  - Também não faz: ablação de profundidade; variação de tamanho; ensaios reais em grande escala (o G1-D tem 10 pares de posição e um seed por braço do teste de foto).
- **Limitações declaradas:** O texto não tem seção de limitações própria. Pontos declarados: num cenário estático, um localizador determinístico que erra repete o erro na mesma imagem (Seção 1); o conflito dirigido usa poses de objeto do simulador para colocar os recortes no treino (Seção 3.3 e Apêndice A); o teste de restrição por fase tem só duas sementes (Seção 7.2); o Impacto declara o risco de apertar um controle não reversível em um espaço físico (Impact Statement).
- **Código/dados:** Não informado (não há URL no texto).
- **Trechos de prova:**
  1. "reaches toward blue in 19 of 20 trials with the zoom fixed on red"
  2. "press the distractor first in all 480 trials"
  3. "first-grasp errors fall from 78 to 4 in 360 trials"
  4. "raises red-block placements on the G1-D from 4 to 19 of 20"
  5. "For similar-colored bulbs, we predict a break-even error rate of 38.4% and estimate 37.7% on 160 new layouts"
  6. "RVT-2 corrects 0, 176, and 318 of the 320 wrong anchors"
  7. "The G1-D places red in the box in 19 of 20 trials, up from four"
  8. "Neither RVT-2 nor SAM2Act plans its first approach to the target in any of the 75 layouts"
  9. "distractor choices out of 205 for the six checkpoints with added conflict at bulb closure"
  10. "the anchors differ by a median 1.8 cm horizontally"

---

