# O que compõe a mancha: análises exploratórias (24/12/2026, só CPU)

**Tudo aqui foi decidido depois de ver os dados.** São hipóteses para testar em dados novos, não confirmações. Usa as 14.400 execuções dos dois treinos `varias` nos 10 objetos, e nenhuma simulação nova.

## Método

A forma da mancha em cada ângulo é escrita como parte fixa na mesa (`f`) + parte presa na câmera (`g`). `g` positivo = mancha comprida na linha de visão da câmera; 0 = câmera sem efeito. A mão é medida 2 cm acima da altura de fechamento, na última passagem por ali, e só enquanto o objeto ainda não se mexeu (2 mm).

## Resultados

| Mão 2 cm acima, antes do contato | Treino 1 | Treino 2 |
|---|---|---|
| Giro comum | 0,58 [0,46; 0,68] | 0,58 [0,46; 0,74] |
| Parte da câmera, na linha de visão | 0,34 [0,27; 0,40] | 0,35 [0,28; 0,42] |
| Parte da câmera, fora da linha de visão | 0,00 [−0,05; 0,04] | −0,04 [−0,09; 0,03] |
| Parte fixa (tamanho) | 0,24 [0,16; 0,32] | 0,24 [0,14; 0,33] |

1. **O giro existe antes do contato.** Entre 1 e 8 cm de altura fica de 0,48 a 0,60 nos dois treinos. Ele não vem de a garra bater no objeto.
2. **A parte da câmera aponta para a linha de visão.** É o que se espera de erro de profundidade com uma câmera só. O espalhamento é de 1,3 a 1,4 cm nessa direção e de 0,7 a 0,75 cm de lado (variância 3,3 a 3,5 vezes maior; esse número inclui a parte fixa).
3. **O giro surge na descida final.** Trinta a quarenta passos antes de fechar é cerca de 0; vinte passos antes, 0,28 a 0,34.
4. **Um modelo com parte fixa e parte da câmera por objeto prevê o outro treino melhor** que um só fixo ou só câmera (erro 0,09 a 0,11, contra 0,20 a 0,26; medida no fechamento). Um giro único de 0,5 a 0,6 fica perto (0,13), então os dados atuais não separam bem as duas descrições.
5. **O modelo de uma vista também mostra a parte da câmera na lata:** 0,39 [0,06; 0,76], contra 0,40 e 0,39 dos dois `varias`. É só um objeto e o intervalo é largo, mas enfraquece a ideia de que as vistas do treino criam o giro.
6. **Erro grande custa pegas nos dois eixos.** Acima de 2 cm na linha de visão, pega 57 a 58%, contra 79 a 82% abaixo de 0,5 cm. De lado, cada centímetro custa mais, mas erros grandes são raros.

## A parte fixa vem das demonstrações? Não está provado

- A favor: a mancha das demos tem direção média de 8,5°, e a do modelo em 0°, de 4° a 8°. No fechamento, a parte fixa se parece com as demos (similaridade 0,87 e 0,79; p = 0,003 e 0,004, trocando os objetos).
- Contra: comparando só objetos do mesmo lugar da mesa e antes do contato, a semelhança com a parte fixa deixa de ser clara (p = 0,20 e 0,22). A semelhança geral pode vir só do lugar.
- Confusão: a direção das demos quase coincide com a da câmera original (13° e 7°) e é perpendicular à abertura dos dedos (83°). Nestes dados, demos, câmera de treino e garra não se separam. Só um treino com demos diferentes resolve.

Também aparece um desvio médio de cerca de 0,7 cm para um lado fixo em relação à câmera, nos dois treinos, medido no fechamento. A causa não foi investigada.

Reproduzir: `src/partes.py 42|43|modelos|tempo|poder`, `src/contato.py 42|43`, `src/planejar.py outros|poder|demos|falha`. Saídas em `runs/partes/`.
