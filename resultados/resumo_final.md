# Resumo dos resultados (24/12/2026)

**Pergunta:** de onde vem a direção do erro em VLAs? Muda-se uma coisa por vez e vê-se se a mancha de erros acompanha.

**Resposta até aqui:** no π0.5 treinado com várias vistas, a câmera explica parte da direção. Para cada grau de câmera, a mancha gira cerca de meio grau. Isso se repetiu em um segundo treino, com o critério fixado antes dos testes. A origem do restante continua desconhecida.

![Giro por objeto nos dois treinos](confirmacao.png)

## Confirmação (segundo treino, 10 objetos, 7.200 execuções)

| Giro comum aos 10 objetos | Treino 1 (semente 42) | Treino 2 (semente 43) |
|---|---|---|
| **Alvo no fechamento (principal na confirmação)** | 0,59 [0,42; 0,74] | **0,52 [0,33; 0,65]** |
| Alvo na posição inicial | 0,72 [0,16; 1,12] | 0,49 [0,26; 0,76] |
| Primeiro comando de fechar | 0,52 [0,24; 0,75] | 0,49 [0,27; 0,75] |
| Só execuções sem empurrão | 0,49 [0,37; 0,58] | 0,46 [0,31; 0,58] |

0 = não gira; 1 = gira junto. O critério era excluir 0 (câmera influencia) e, se excluísse também 1, giro parcial. **Os dois foram atingidos.**

Por objeto, no treino 2, alvo no fechamento: 6 parciais, 2 giram, 1 impreciso (salad dressing) e 1 no sentido contrário (tomato sauce, −1,23 [−2,06; −0,55]). No tomato sauce a mancha é quase redonda em +15° e +30° (alongamento 1,17 e 1,26), o que deixa o eixo mal definido, mas o resultado contrário fica registrado.

Verificações feitas depois dos dados (exploratórias):
- Tirando um objeto por vez, o giro comum fica entre 0,50 e 0,55.
- Embaralhando qual câmera gerou cada mancha, o giro comum fica em torno de 0 (95% entre −0,17 e 0,18), nos dois treinos.
- Todas as 7.200 execuções estão presentes e todos os ângulos são válidos (pelo menos 124 de 144).

## O que se sustentou

1. **A câmera influencia a direção do erro**, em parte, nos dois treinos do π0.5 `varias`.
2. **A mancha não segue a linha mão-objeto** (0,11 [−0,25; 0,64]). Testado só na lata, com um treino.
3. **A garra não gira com a câmera**, então o giro da mancha não vem dela. Conferido no treino 1.

## O que não se sustentou

1. **"O erro gira junto com a câmera"** (a tese original). O giro é parcial.
2. **Giro em cada objeto, com o alvo na posição inicial.** A média simples dos objetos inclui 0 nos dois treinos: 0,23 [−0,28; 0,69] e 0,39 [−0,06; 0,72]. No fechamento, a média simples do treino 2 também inclui 0 por pouco, 0,35 [−0,04; 0,59], puxada pelo tomato sauce.
3. **A confirmação forte antiga** (lata e tomato sauce, posição inicial): falhou nos dois objetos.
4. **O lugar na mesa explicar o giro:** sem efeito detectado nos dois treinos (p = 0,43 e 0,38).
5. **Diferença entre treinar com uma e com várias vistas:** não demonstrada. O modelo de uma vista não mostrou giro na lata (0,17 [−0,26; 0,73]), mas a comparação é imprecisa.

## Limites

- A medida principal foi trocada depois do treino 1. Ela só vale como confirmação no treino 2, e o paper precisa contar isso.
- Um só modelo com o efeito (π0.5 com LoRA, sem câmera de punho), um simulador e 10 objetos da mesma suíte. Os dois treinos usam a mesma receita e as mesmas cenas.
- OpenVLA quase não pega com a câmera girada, e o OFT-Plus não girou (−0,08 [−0,39; 0,35]); a câmera de punho pode ser o motivo, mas isso não foi testado.
- A parte que não gira ainda não tem causa identificada.
- A busca na literatura foi curta. Falta ler o arXiv 2610.27277 antes de escrever.

## O que está aberto

- **As vistas do treino mudam o giro?** Rodar o modelo de uma vista, já treinado, nos 10 objetos.
- **De onde vem a parte fixa?** Candidatos: direção presente nas demonstrações, base do robô, mesa.
- **Vale para outro modelo?** Exige outro VLA sem câmera de punho que funcione com a câmera girada.

Detalhes: `fase1.md`, `fase2.md`, `robustez.md`, `origem.md`. Reproduzir: `python src/origem.py --s43 [--atual|--comando]`, `python src/conferir_confirmacao.py PARTE [--s43]` e `python src/figura_confirmacao.py`. Brutos: `runs/origem_s43/` e `runs/robustez/3_s43_*`. Checkpoint: `runs/fase2/1_treino_varias_s43/params_15000`.
