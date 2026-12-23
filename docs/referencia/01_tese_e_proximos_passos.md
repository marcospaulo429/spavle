# Tese e próximos passos

Este arquivo é para o agente que vai organizar o repositório e rodar os experimentos. Responsável: Marcos (CEIA/UFG). Alvo: SpaVLE @ ICLR 2027, prazo 25/01/2027. Versão de 22/12/2026.

**Leia nesta ordem:** este arquivo, depois `02_trabalhos_relacionados.md`. Use `03_fichas_30_papers.md` só para consultar um paper específico.

**Situação:** ainda não existe código nem resultado nosso. Datas, tamanhos de amostra e limites de decisão são propostas.

**Primeira entrega:** a resposta do E1, com 500 execuções. Não treine nada antes dela.

---

## 1. A tese

> Os erros de alcance de um VLA têm direção, e essa direção revela em que referencial ele guarda o espaço. Girando só a câmera, dá para medir quanto do erro vem da câmera, do corpo do robô, do caminho da mão e da posição decorada no treino.

**Exemplo.** O robô tenta pegar uma lata muitas vezes. Marcamos na mesa onde a garra fechou em cada tentativa. Se as marcas formam uma mancha comprida, ela aponta para algum lugar. Giramos só a câmera em 30° e repetimos. Se a mancha gira junto, o erro nasce na visão da câmera. Se fica parada, nasce em outro lugar.

**De onde vem a ideia.** McIntyre et al. (1997, 1998) fizeram isso com pessoas apontando para alvos. A forma do erro indicava o referencial usado pelo cérebro.

**O que é novo.** Nos 30 papers lidos, nenhum mede a forma do erro de alcance de um VLA e gira só a câmera para ver se ela acompanha. Isso não garante ineditismo. A busca precisa ser refeita antes de submeter.

### Perguntas

- **P1.** O erro tem direção preferida?
- **P2.** Ela segue a câmera, a base, a linha mão-objeto ou o ponto do treino? **É a contribuição principal.**
- **P3.** O tamanho do objeto causa parte do erro?
- **P4.** Treinar com várias câmeras muda o referencial ou só reduz o erro?

### O que cada hipótese prevê

| Hipótese | O que acontece ao girar a câmera |
|---|---|
| Câmera | A mancha gira junto, perto do mesmo ângulo |
| Base do robô | A mancha não gira |
| Linha mão-objeto | Não gira com a câmera, mas muda quando a mão parte de outro lugar |
| Ponto do treino | O erro médio de cada posição continua apontando para o ponto do treino |

---

## 2. Geometria do LIBERO-Object

Posições lidas no simulador, em metros, no referencial do mundo:

| Item | x | y | z |
|---|---|---|---|
| Base do robô | −0,60 | 0,00 | 0,00 |
| Câmera `agentview` (abertura vertical de 45°) | 0,897 | 0,00 | 0,65 |
| Mão no início | −0,148 | 0,00 | 0,261 |
| Centro do alvo, alphabet soup | −0,12 | −0,24 | |
| Centro do alvo, tomato sauce | 0,05 | −0,10 | |

No treino, o alvo aparece a até 2,5 cm desses centros em cada eixo.

Ângulo de cada eixo no plano da mesa, visto do alvo. Um eixo não tem sentido, então vai de 0° a 180°:

| Alvo | Câmera em 0° | Câmera em +30° | Base | Mão-objeto |
|---|---|---|---|---|
| Alphabet soup | 13° | 43° | 153° | 97° |
| Tomato sauce | 7° | 37° | 171° | 153° |

**O que isso muda:**

1. **Comece pela alphabet soup.** Os três eixos já estão bem separados com a câmera original: 40° entre câmera e base.
2. **A tomato sauce é mais difícil de interpretar.** Câmera e base ficam a 15°, e base e mão a 18°.
3. **Gire primeiro para +30°.** Na alphabet soup, a separação entre câmera e base sobe para 70°. Em −30° ela cai para 10°, e só a mudança de ângulo distingue as hipóteses.

Ângulo positivo é anti-horário visto de cima, com a câmera girando em torno do alvo. Em +30°, ela vai para perto de (0,64; 0,48).

---

## 3. O que medir

**Erro:** posição da mão no primeiro fechamento − ponto de pega ideal, no plano da mesa.

- **Primeiro fechamento:** primeiro passo em que o comando da garra passa de aberto para fechado, como em [Zhang et al., 2026b](https://arxiv.org/abs/2611.32206).
- **Ponto ideal:** onde um controlador roteirizado pega o mesmo objeto. Não use o centro do objeto sem conferir.
- **Se a garra nunca fechar:** guarde a menor distância ao alvo e conte o caso à parte. Não misture com os outros.

| Métrica | Como calcular |
|---|---|
| Erro constante | Média do erro em cada posição |
| Erro variável | Covariância dos desvios em relação à média de cada posição, dividida por n − k (k = número de posições) |
| Alongamento | Raiz de (maior autovalor ÷ menor autovalor); 1 é redondo |
| Eixo principal | Autovetor do maior autovalor, em ângulo de 0° a 180° |
| Coeficiente de giro | Inclinação entre o ângulo da mancha e o da câmera; 1 acompanha, 0 não acompanha |
| Peso de cada direção | Regressão do erro nas direções da câmera, da base, da mão e do treino |
| Efeito do tamanho | Centímetros de desvio na linha da câmera por 10% de mudança no tamanho |
| Contexto | Sucesso da task e fração sem fechamento |

**Estatística:** bootstrap agrupado por posição, 10.000 reamostragens, intervalo de 95%.

**Cuidados:**

- O alongamento estimado é sempre 1 ou mais, mesmo com erro redondo. Compare com uma simulação de erro redondo e mesmo n, não só com o valor 1.
- Ângulo de eixo dá a volta em 180°: 179° e 1° são vizinhos. Use estatística circular com o ângulo dobrado.
- Se a mancha for quase redonda, o eixo não significa nada. Não interprete o ângulo.

**Registre em todo passo:** posição e orientação da mão, posição do objeto, ação completa, comando e abertura da garra, pose da câmera e da base. **Por execução:** modelo, commit, checkpoint, task, posição, pose inicial, ângulo, tamanho, semente, sucesso e vídeo de uma amostra.

---

## 4. Modelos e links

| Uso | Modelo | Câmera de punho |
|---|---|---|
| E1 e E3 | [openvla-7b-finetuned-libero-object](https://huggingface.co/openvla/openvla-7b-finetuned-libero-object) | Não |
| Segundo modelo do E1 | NORA para LIBERO-Object, em [declare-lab](https://huggingface.co/declare-lab) | Não |
| E2, principal | π0.5 treinado sem punho e com várias câmeras | Não |
| E4 | π0.5 treinado sem punho e com uma câmera | Não |
| E2, plano B | [OpenVLA-OFT-Plus](https://huggingface.co/Sylvest/openvla-7b-oft-finetuned-libero-plus-mixdata) | Sim |

Código: [LIBERO](https://github.com/Lifelong-Robot-Learning/LIBERO), [OpenVLA](https://github.com/openvla/openvla), [LIBERO-Plus](https://github.com/sylvestf/LIBERO-plus), [openpi](https://github.com/Physical-Intelligence/openpi).

- **O OpenVLA é determinístico.** Repetir a mesma cena dá o mesmo resultado, então a variação vem da pose inicial da mão.
- **Não esconda o punho de um modelo que treinou com ele.** No π0.5, isso derruba o sucesso para 2,0% ([Elseiagy e Li, 2026](https://arxiv.org/abs/2612.32277)).
- **O OpenVLA comum não serve para o E2.** Ele quase não funciona com a câmera deslocada.
- **O LIBERO-Plus substitui a instalação do LIBERO.** Use ambientes separados.
- **Siga o pré-processamento do avaliador oficial do OpenVLA:** imagem girada em 180°, corte central, sinal da garra invertido e 10 passos parados no início.

---

## 5. Próximos passos

### E0. Preparar (23 e 24/12)

1. Organizar o repositório, fixar versões e registrar os commits usados.
2. Rodar o avaliador oficial do OpenVLA no LIBERO-Object, sem mudanças. O repositório dele publica a referência de sucesso.
3. Criar as intervenções: posição do objeto, pose inicial da mão, ângulo da câmera e tamanho do objeto.
4. Salvar uma imagem de cada intervenção e conferir a olho.
5. Rodar o controlador roteirizado nas mesmas posições. Ele define o ponto ideal e o erro da própria medição.
6. Testar a análise com dados sintéticos: uma mancha redonda e uma comprida com ângulo conhecido.

**Só avance se:** o sucesso ficar perto da referência, o erro do controlador for bem menor que o do VLA e a análise recuperar o ângulo sintético.

### E1. O erro tem direção? (26 a 28/12)

- Alphabet soup, câmera original, OpenVLA.
- Grade de 5 × 5 posições, até 5 cm do centro do treino em cada eixo.
- 20 poses iniciais por posição: metade com a mão mais à esquerda, metade mais à direita.
- Total: **500 execuções**, até 280 passos cada. Rode 20 antes, como teste.
- Se sobrar tempo, repetir com tomato sauce e com o NORA.

**Siga se** o alongamento passar de 1,5, o intervalo ficar acima do esperado para um erro redondo e menos da metade do erro apontar para o ponto do treino.

**Reveja a tese se** a mancha for redonda nas duas latas.

**Atenção:** o E1 só mostra que existe direção. Dizer que ela vem da câmera depende do E2.

### Decisão com o Marcos (29/12)

Pare aqui e entregue o resumo do E1. O Marcos decide se segue para o treino.

### E2. A direção gira com a câmera? (30/12 a 07/01)

- π0.5 sem punho e com várias câmeras, seguindo [2608.06965](https://arxiv.org/abs/2608.06965): 10.000 passos, lotes de 192 pares.
- Câmera girando em torno do centro do alvo, sempre apontada para ele, com distância e altura fixas. Robô, objetos e luz ficam iguais.
- Comece por 0° e +30° (1.000 execuções). Depois −30° e ±15°. Total: 2.500.
- O 0° também precisa apontar para o alvo, senão a mudança de mira se mistura com o giro.
- Se o treino não estiver pronto até 05/01, use o plano B.

### E3. O tamanho engana? (08 a 11/01)

- Fatores 0,8, 0,9, 1,0, 1,1 e 1,25, com a base do objeto no mesmo ponto. Total: 2.500 execuções.
- Confirme com o controlador que a garra pega todos os tamanhos e recalcule o ponto ideal para cada um.
- Repita 0,8 e 1,25 com a câmera em +30°, usando o modelo do E2.

### E4. O treino muda o referencial? (12 a 15/01)

- Repetir o E2 no π0.5 de uma câmera, com 0°, ±5° e ±15°.
- Previsão extra: com uma câmera só, a mão deve ir para onde o objeto estaria se a câmera não tivesse girado.

### E5. Deixar robusto (até 18/01)

1. Ketchup e milk.
2. Outra altura e outra distância de câmera.
3. Um modelo com punho, para medir quanto ele corrige.
4. Deslocar robô, câmera e objetos juntos.
5. Outra semente de treino.

### Escrita (16 a 23/01)

Nova busca na literatura em 20/01 e envio em 23/01.

---

## 6. Regras para o agente

1. **Não mude os limites de decisão depois de ver os dados.** Se um limite parecer errado, avise antes de rodar.
2. **Guarde todos os resultados**, inclusive os negativos e as falhas.
3. **Não preencha dado que faltou.** Marque como ausente e diga o motivo.
4. **Pergunte ao Marcos antes de** treinar, apagar resultados, publicar algo ou trocar de modelo.
5. **Se algo não bater com este arquivo**, vale o que o código e o simulador mostrarem. Registre a diferença.

**Entregue ao fim de cada etapa:** o que rodou, quantas execuções valeram, a tabela de métricas com intervalos, o gráfico das manchas com os eixos desenhados e a recomendação de seguir ou parar.

---

## 7. Riscos

| Se acontecer | Fazemos |
|---|---|
| Quase todo o erro aponta para o treino | O foco vira medir a proporção entre treino e câmera |
| O OpenVLA falha fora do centro e quase não fecha a garra | Reduzir a grade para ±2,5 cm e testar o NORA |
| O π0.5 não fica pronto | Plano B, avisando que o punho pode esconder o efeito |
| A mancha segue a linha mão-objeto | Continua sendo resultado: combina com o Homeward, em que a direção inicial é quase certa e o tamanho do passo erra em 17 a 28% |
| Alguém publica antes | O foco vai para P3 e P4 |

O vizinho com maior risco de publicar antes é [Shen et al., 2026b](https://arxiv.org/abs/2612.23524): 259 de 269 falhas de alcance ocorreram em alvos deslocados na direção da câmera.
