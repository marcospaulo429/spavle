# Próximos experimentos (aprovados pelo Marcos em 24/12/2026)

**História do paper:** com uma câmera só, o erro de um VLA é maior na linha de visão, e por isso gira quando a câmera gira. O restante da direção é fixo e pode ser herdado das demonstrações. Cada experimento abaixo tenta derrubar uma parte disso.

**Medida principal, fixada agora para dados novos:** partes `f` e `g` da mancha, com a mão 2 cm acima da altura de fechamento e o objeto ainda parado (`resultados/partes.md`). Bootstrap de objetos, posições e poses; ângulo válido com pelo menos 100 de 144. Sempre reportar também o giro comum no fechamento, a medida confirmada em 24/12.

Tempos de GPU medidos nesta máquina: cerca de 30 min por objeto com 5 ângulos, e cerca de 6 h por treino.

| Ordem | Experimento | Pergunta | GPU | Treina? |
|---|---|---|---|---|
| 1 | Câmera a ±45°, nos dois treinos, 10 objetos | São mesmo duas partes ou um giro só? | ~4 h | não |
| 2 | Modelo de uma vista, 10 objetos | O efeito existe sem treino com várias câmeras? | ~5 h | não |
| 3 | Demos com mancha redonda x comprida | A parte fixa vem das demos? | ~22 h | 2 treinos |
| 4 | Duas câmeras de cena a 90° | O erro na linha de visão diminui? | ~14 h, estimativa grosseira | 1 treino |
| 5 | Segundo VLA sem câmera de punho | Vale fora do π0.5? | só após piloto | provável |

## Critérios

1. **±45°.** Os modelos são ajustados só em 0°, ±15° e ±30° (já existentes) e preveem os dados novos. Duas partes preveem mancha mais redonda em ±45°; giro único prevê a mesma forma. Vence o de menor erro nos dois treinos; se divergirem, fica em aberto. O treino viu vistas de até ±45°, então este é o limite.
2. **Uma vista** (0°, ±15°, ±30°). `g` exclui 0: o efeito não depende de treinar com várias câmeras. `g` inclui 0 e a diferença pareada para o `varias` exclui 0: depende. Outro caso: impreciso. Precisão esperada do `g`: desvio de 0,03 a 0,04 no `varias`, provavelmente pior aqui, porque este modelo pega menos (8 a 20% na lata).
3. **Demos** (desenho melhorado em 24/12, antes de treinar). 25 das 50 demos por objeto em dois conjuntos: `redonda`, sem direção, e `comprida`, com a direção e a força das demos completas. Os dois foram casados em tamanho da mancha, erro médio e duração (`src/selecao_demos.py`). O controle era um sorteio; mudou porque a seleção redonda também reduz o espalhamento, e o sorteio misturaria as duas causas. Medida: `f` projetada na direção de `f` dos dois `varias`, `redonda` menos `comprida`. Exclui 0 para baixo: a parte fixa vem das demos. Inclui 0: não demonstrado. `g` é reportado; a previsão é que não mude. Limites: a lata e o tomato sauce não ficaram totalmente redondos; os conjuntos têm 13 a 18 demos em comum, o que reduz o contraste.
4. **Duas câmeras.** A segunda fica a 90° da principal e gira junto. Mesma receita do `varias`, com duas imagens. Medida: `g` do modelo de duas câmeras menos `g` do `varias`, pareada, contra cada semente. Exclui 0 para baixo nas duas: a segunda câmera reduz o erro na linha de visão. Inclui 0: não demonstrado. Limite: `g` normaliza pelo tamanho da mancha; reportar também o espalhamento em cm e a taxa de pega.
5. **Segundo VLA: SmolVLA** (aprovado pelo Marcos em 25/12: "pode fazer tudo que achar necessario"; definido antes de qualquer dado dele).
   - **Treino:** `lerobot/smolvla_base` (revisão 5e8d12a6), modelo inteiro treinável, pesos em fp32 com autocast bf16, só a câmera de cena, estado zerado, previsão de 10 ações e execução de 5. Mesmos dados, vistas (`varias`) e normalização do π0.5; semente 42. Passos e lote: o que couber em cerca de 12 h, fixados pela velocidade medida, sem olhar a direção do erro. Usa-se sempre o checkpoint final.
   - **Porta de entrada:** lata e butter em 0° e ±30°. Só segue para os 10 objetos se os seis casos tiverem pelo menos 100 de 144 fechamentos válidos. Se falhar, é permitido um único novo treino, com mais passos; as duas tentativas são relatadas.
   - **Medida e critério:** os mesmos dos experimentos 1 a 4. `g` na linha de visão exclui 0 para cima: o efeito existe em um segundo VLA. Inclui 0: não demonstrado. Reportar também `f`, giro comum no fechamento, pega e cada objeto.

Análise de 1 a 4 em `src/experimentos.py`, escrita antes dos dados.

Resultado negativo em qualquer um entra no paper.

## O que um revisor atacaria (lista de parada, 25/12)

Não dá para medir a chance de aceite. O trabalho para quando cada ponto estiver resolvido ou declarado como limite no texto:

- [x] Repetiu em outro treino, com critério fixado antes (semente 43).
- [x] A explicação prevê ângulos novos (experimento 1).
- [x] Não depende de treinar com várias vistas (experimento 2), com ressalva: nesse modelo o eixo sai da linha de visão.
- [x] Origem da parte fixa testada com treino controlado (experimento 3): não demonstrada; vai como limite.
- [x] Intervenção que deveria reduzir o efeito (experimento 4): reduziu, em um treino.
- [ ] Segundo VLA (experimento 5).
- [ ] Trabalhos próximos lidos e citados; busca repetida em 20/01.
- [ ] Rascunho completo, compilado, anônimo, no limite de páginas; todo número conferido contra a saída dos scripts.
- [ ] Texto final escrito pelo Marcos e declaração de uso de IA.

## Onde parar

- **Mínimo:** 1 e 2 (cerca de 9 h, sem treinar).
- **Recomendado:** 1, 2 e 3 (cerca de 31 h). Responde às duas metades da pergunta.
- **Forte:** mais o 4 ou o 5. Entre os dois, o 5 responde à maior crítica (um só modelo); o 4 dá a consequência prática com menos risco.

## Calendário (envio em 23/01, prazo em 25/01/2027)

| Datas | O que fazer |
|---|---|
| até 30/12 | experimentos 1 e 2 |
| 31/12 a 06/01 | experimento 3; piloto do 5 |
| 07/01 a 13/01 | experimento 4 ou 5 |
| 08/01 a 18/01 | escrita e figuras |
| 20/01 | nova busca na literatura |
| 23/01 | envio |

## Formato

O [site do SpaVLE](https://spavle-iclr-2027.github.io/) confirma o prazo de 25/01 (AoE) e oferece: regular (até 9 páginas), curto (até 4), tiny (até 2) e Spatial Failure Atlas (até 2, uma falha espacial nova e reproduzível, com pelo menos 10 exemplos). Sugestão: **curto, 4 páginas**. O Atlas é a alternativa se os experimentos novos falharem. Revisão duplo-cega, modelo LaTeX do ICLR 2027, sem anais.

**Uso de IA (FAQ do SpaVLE e modelo do ICLR 2027, lidos em 24/12):** é permitido usar IA na escrita e na pesquisa, com declaração obrigatória. Artigos feitos só por IA não são aceitos, e o texto precisa ser **principalmente de autoria humana**. Então o texto gerado aqui é rascunho: o Marcos escreve a versão final, e a declaração descreve o uso real (código, execução, análise e rascunho). O modelo de LaTeX está em `artigo/`; o compilador, em `envs/tectonic/tectonic`.
