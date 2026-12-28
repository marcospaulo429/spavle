# Loop autônomo do artigo

Aprovado pelo Marcos em 27/12/2026. Regras no `CLAUDE.md`; revisão pela skill `revisor`. **Os revisores não podem ver este arquivo**, para não saberem a meta nem as notas.

## Meta e parada
Para quando acontecer a primeira:
1. **Meta:** mediana dos três revisores em 8 ou mais, sem crítica grave que proceda em aberto.
2. **Estagnou:** duas voltas seguidas sem a mediana subir.
3. **Limite:** 6 treinos novos (não contam os experimentos 1 a 7) ou 15/01/2027.
4. **Tese derrubada:** um resultado contradiz a tese central. Parar e chamar o Marcos.

Ao parar por 2, 3 ou 4, dizer que a meta não foi atingida e por quê.

## Uma volta
1. Terminar o que está rodando; analisar pelo critério fixado; registrar, mesmo se negativo; atualizar rascunho e plano.
2. Chamar a skill `revisor`: três notas, releitura do artigo com as críticas, conferência nos dados.
3. Corrigir texto e análises de CPU.
4. Só então decidir se falta um experimento novo. No máximo um por volta, com critério commitado antes.
5. Sem experimento novo: se houve correção relevante, nova volta de revisão; senão, parar.

## Fila
- Experimento 6 (sala de estar): concluído em 27/12; critério atingido por pouco, ausente no fechamento.
- Experimento 7 (vistas em +30°): concluído em 27/12; parte fixa presa ao mundo.

- Experimento 8 (duas câmeras, semente 43): concluído em 28/12, 16h42; critério atingido, redução repetida (0,13 nos dois treinos).

- Experimento 9 (câmera de punho): critério em `docs/proximos_experimentos.md`; **não iniciado, espera o Marcos liberar a GPU**.

Treinos novos usados: 1 de 6.

## Voltas
Antes do loop, com outros pedidos e um revisor só, portanto não comparáveis: 5 (26/12) e 6 (27/12).

| Volta | Data | Commit | Notas | Mediana | Graves abertas | Decisão |
|---|---|---|---|---|---|---|
| 1 | 27–28/12 | `e1e8306` | 7, 7, 7 | 7 | nenhuma | texto corrigido; experimento 8 (duas câmeras, semente 43) |
| 2 | 28/12 | `aaeadd8` | 7, 7, 7 | 7 | nenhuma | texto e figura corrigidos; experimento 9 (câmera de punho) definido, espera a GPU |

### Volta 1: conferência das críticas

Notas: robótica 7, raciocínio espacial 7, método e estatística 7. Os três aceitariam; nenhuma fraqueza grave. Análises em `runs/analises/volta1/`, todas exploratórias.

| Crítica | Quem | Procede? | O que foi feito |
|---|---|---|---|
| Decomposição não é única, mas a tese a afirma | 3 | sim | tese, resumo e introdução reescritos |
| Queda de `g` no treino em +30° sem comentário; a queda com duas câmeras vem de um treino | 3 | sim | texto; duas câmeras menos +30°: −0,10 [−0,20; −0,01]; experimento 8 |
| Pose inicial pode explicar a mancha | 1 | em parte | explica 13 a 15% (24% no SmolVLA); sem ela `g` é 0,28 [0,20; 0,34], 0,30 [0,24; 0,36] e 0,26 [0,18; 0,32] |
| Nada liga a direção às falhas | 1 | sim | falhas se afastam mais na linha de visão que de lado: diferença de 0,32 [0,15; 0,51] e 0,29 [0,15; 0,44] cm |
| Sala mais fraca do que o texto sugere | 1 | sim | texto: só um objeto exclui 0 |
| Modelo de uma vista é evidência fraca | 2 | sim | saiu do resumo e da introdução; ressalva no texto |
| Câmera de punho fora do resumo | 2 | sim | incluída |
| Média da Tabela 3 difere do texto | 2 | não é erro | ajuste conjunto x por objeto; explicado na legenda |
| Garra pode explicar a parte fixa | 1 | possível | dedos abrem a cerca de 82°, `f` fica a 62–71° disso; citada como candidata, não testada |
| Checkpoint e raio das poses | 1 | sim | informados (base do π0.5; 0,8 e 1,6 cm) |

### Volta 2: conferência das críticas

Notas: robótica 7, raciocínio espacial 7, método e estatística 7. Os três aceitariam; nenhuma fraqueza grave. A mediana não subiu: é a primeira volta sem subir (com duas seguidas, o loop para). Análises em `runs/analises/volta2/`, exploratórias.

| Crítica | Quem | Procede? | O que foi feito |
|---|---|---|---|
| Alcance com câmera de punho incerto | 3 | sim | resumo cita o teste de um objeto; só experimento resolve: experimento 9 |
| "Mais da metade" depende da referência (+30° tem 0,22) | 3 | sim | resumo dá 0,35 para 0,13 e diz que varia entre políticas; RQ3 diz "em relação a A e B" |
| Decomposição não identificada; Tabela 1 omite o rival | 3 | sim | rival na Tabela 1, sem negrito; texto: descrição compacta, não mecanismo |
| Falhas na linha de visão podem ser efeito da mancha mais larga | 1 | **sim** | dividido pelo desvio de cada eixo: 0,10 [−0,03; 0,21] em A e 0,08 [−0,03; 0,20] em B. A afirmação saiu do resumo e foi corrigida no texto |
| Parte fixa: frase forte demais, um treino | 2 | sim | resumo: "em um treino", "aponta para" |
| ±45° está dentro das vistas de treino | 1 | sim | dito na Tabela 1 e na RQ2 |
| Altura de leitura pode criar o efeito | 1 | não | `g` igual a 1, 2, 3 e 4 cm e em altura absoluta (0,32 a 0,36 em A e B; 0,11 a 0,14 com duas câmeras) |
| Segunda câmera só em tabela; seção 4.3 densa | 3 | sim | Figura 1c nova; 4.3 encurtada; modelo de uma vista foi para o apêndice |
| Causa da queda na segunda cena | 2 | em aberto | texto diz que a causa está em aberto |

## GPU reservada (pedido do Marcos, 28/12/2026)
- O experimento 8 roda até o fim (treino e testes). Depois, a GPU fica com o Marcos: não iniciar treino nem teste até ele avisar que liberou.
- Enquanto isso, seguir só na CPU: analisar o experimento 8, atualizar o artigo, fazer a volta 2 com a skill `revisor`, conferir e corrigir. Se a volta 2 pedir experimento novo, registrar o critério e esperar a liberação.
