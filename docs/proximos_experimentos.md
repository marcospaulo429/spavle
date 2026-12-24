# Próximos experimentos (proposta de 24/12/2026, aguardando o Marcos)

**História do paper:** com uma câmera só, o erro de um VLA é maior na linha de visão, e por isso gira quando a câmera gira. O restante da direção é fixo e pode ser herdado das demonstrações. Cada experimento abaixo tenta derrubar uma parte disso.

**Medida principal, fixada agora para dados novos:** partes `f` e `g` da mancha, com a mão 2 cm acima da altura de fechamento e o objeto ainda parado (`resultados/partes.md`). Bootstrap de objetos, posições e poses; ângulo válido com pelo menos 100 de 144. Sempre reportar também o giro comum no fechamento, a medida confirmada em 24/12.

Tempos de GPU medidos nesta máquina: cerca de 30 min por objeto com 5 ângulos, e cerca de 6 h por treino.

| Ordem | Experimento | Pergunta | GPU | Treina? |
|---|---|---|---|---|
| 1 | Câmera a ±45°, nos dois treinos, 10 objetos | São mesmo duas partes ou um giro só? | ~4 h | não |
| 2 | Modelo de uma vista, 10 objetos | O efeito existe sem treino com várias câmeras? | ~5 h | não |
| 3 | Demos com mancha redonda x demos sorteadas | A parte fixa vem das demos? | ~22 h | 2 treinos |
| 4 | Duas câmeras de cena a 90° | O erro na linha de visão diminui? | ~14 h, estimativa grosseira | 1 treino |
| 5 | Segundo VLA sem câmera de punho | Vale fora do π0.5? | só após piloto | provável |

## Critérios

1. **±45°.** Os modelos são ajustados só em 0°, ±15° e ±30° (já existentes) e preveem os dados novos. Duas partes preveem mancha mais redonda em ±45°; giro único prevê a mesma forma. Vence o de menor erro nos dois treinos; se divergirem, fica em aberto. O treino viu vistas de até ±45°, então este é o limite.
2. **Uma vista** (0°, ±15°, ±30°). `g` exclui 0: o efeito não depende de treinar com várias câmeras. `g` inclui 0 e a diferença pareada para o `varias` exclui 0: depende. Outro caso: impreciso. Precisão esperada do `g`: desvio de 0,03 a 0,04 no `varias`, provavelmente pior aqui, porque este modelo pega menos (8 a 20% na lata).
3. **Demos.** 25 das 50 demos por objeto, escolhidas para a mancha ficar redonda, contra 25 sorteadas, com a mesma receita e semente. Já conferido na CPU: a força da mancha cai de 0,51–0,87 para 0,00–0,27. Previsão: `|f|` cai e `g` não muda. Se `|f|` não mudar, as demos não são a causa. Limite: a seleção também reduz o espalhamento das demos, então é preciso reportá-lo.
4. **Duas câmeras.** Previsão: `g` cai em relação ao `varias`. É a consequência prática do paper: se a causa é profundidade, uma segunda vista corrige.
5. **Segundo VLA.** Candidato a discutir: SmolVLA, por ser pequeno. Piloto primeiro: só segue se tiver pelo menos 100 de 144 fechamentos válidos em 0° e ±30°. **Trocar de modelo exige aprovação do Marcos.**

Resultado negativo em qualquer um entra no paper.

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
