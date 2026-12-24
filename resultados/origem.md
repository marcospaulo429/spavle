# Experimento de origem: 10 objetos, 2 lugares, mesma grade (π0.5 `varias`, semente 42)

Definições em `docs/plano.md` (commit c02c2f2), antes dos dados. ±2,5 cm, 5 ângulos, 144 execuções por ângulo e objeto. Todos os ângulos são válidos. Brutos em `runs/origem/` e `runs/robustez/1_*`.

## Inclinação por objeto (1 = gira junto com a câmera, 0 = não gira)

| Lugar | Objeto | Principal: alvo na posição inicial | Pelo critério | Sensibilidade: alvo no fechamento | Pelo critério |
|---|---|---|---|---|---|
| A | alphabet soup | −0,80 [−2,07; 0,51] | não gira | 0,31 [0,03; 0,56] | parcial |
| A | butter | 0,92 [0,48; 1,36] | gira | 0,59 [0,17; 0,97] | parcial |
| A | ketchup | 0,89 [0,41; 1,59] | gira | 0,62 [0,45; 0,89] | parcial |
| A | milk | 0,00 [−0,85; 0,97] | não gira | 0,56 [0,32; 0,78] | parcial |
| A | chocolate pudding | 1,32 [0,53; 1,89] | gira | 0,97 [0,18; 1,36] | gira |
| B | tomato sauce | 0,49 [−1,18; 1,25] | impreciso | 0,76 [−0,44; 1,55] | impreciso |
| B | cream cheese | −0,33 [−0,84; 0,23] | não gira | −0,15 [−1,18; 0,78] | não gira |
| B | salad dressing | 0,55 [−0,29; 1,85] | impreciso | 0,97 [0,14; 1,94] | gira |
| B | bbq sauce | 0,53 [0,33; 0,77] | parcial | 0,48 [0,31; 0,71] | parcial |
| B | orange juice | −1,25 [−2,01; 0,12] | não testável: redonda em 0° (1,01) | 0,46 [0,22; 0,91] | parcial |

## Respostas às perguntas fixadas (medida principal)

1. **Lugar: sem efeito detectado.** Médias 0,47 (A) e 0,00 (B); diferença 0,47, p = 0,43. Só os 6 inéditos: 0,79, p = 0,40. Com o alvo no fechamento: 0,61 e 0,50, p = 0,70. O padrão de 2 contra 2 que motivou o teste não se manteve.
2. **Grade: resposta mista.** O butter gira nas duas grades (0,98 e 0,92). A lata não (0,98 e −0,80), mas em −30° a mancha dela é redonda (alongamento 1,04), então o eixo ali não significa nada.
3. **Geral:** 3 giram, 1 parcial, 3 não giram, 2 imprecisos, 1 não testável. Média 0,23 [−0,28; 0,69]: **pela medida principal, não há giro geral demonstrado.**

## Giro comum aos 10 objetos (medida secundária, definida antes dos dados)

| Análise | Todos | Lugar A | Lugar B |
|---|---|---|---|
| Alvo na posição inicial | 0,72 [0,16; 1,12] | 0,74 [0,24; 1,15] | 0,69 [−0,50; 1,58] |
| Primeiro comando | 0,52 [0,24; 0,75] | 0,55 [0,27; 0,73] | 0,50 [−0,05; 1,01] |
| **Alvo no fechamento** | **0,59 [0,42; 0,74]** | 0,57 [0,38; 0,74] | 0,61 [0,36; 0,89] |

As três excluem 0. Aqui mancha redonda pesa pouco, o que a inclinação por objeto não faz.

## Verificações exploratórias (depois dos dados)

- **A garra não gira com a câmera:** entre −0,04 e 0,01 grau por grau em todos os objetos. O giro da mancha não vem de a garra girar.
- Só execuções sem empurrão (5.780 de 7.200): 0,49 [0,37; 0,58].
- Tirando um objeto por vez, com o alvo no fechamento: 0,56 a 0,63.

## Leitura

O sinal mais consistente é de **giro parcial, perto de 0,6**, e ele já tinha aparecido na lata a ±5 cm (0,61). Mas a medida que o mostra com clareza era secundária ou de sensibilidade, e a principal não o demonstra. Por isso ele é tratado como **hipótese a confirmar** com o segundo treino, com critério fixado antes (`docs/plano.md`).
Um giro parcial é compatível com uma mistura de causas, câmera mais algo fixo na mesa ou no robô, mas este experimento não identifica a parte fixa.

Reproduzir: `python src/origem.py [--atual|--comando]` e `python src/explorar_origem.py`.
