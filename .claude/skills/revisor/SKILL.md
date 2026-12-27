---
name: revisor
description: Revisão simulada do artigo em paper/ para o workshop SpaVLE @ ICLR 2027, com três revisores independentes e conferência das críticas. Use sempre que for preciso avaliar o rascunho, no loop autônomo ou quando o Marcos pedir revisor, reviewer, nota ou avaliação do paper.
---

# Revisão simulada do SpaVLE

Quem coordena é a conversa principal. Os revisores só leem e dão nota.

## 1. Antes de chamar
- Resultados já no `paper/main.tex`, compilado (`cd paper; ../envs/tectonic/tectonic main.tex`) e com o texto principal em até 4 páginas.
- Commit local do rascunho avaliado. Anote o hash: a nota vale para essa versão.

## 2. Chamar os três revisores
Três subagentes `general-purpose` novos, em paralelo, na mesma mensagem. Nunca continue um revisor antigo. Mande o texto abaixo **sem mudar nada**, exceto `{PERFIL}`. Não conte notas anteriores, meta, o que mudou nem o que você espera.

Perfis, sempre os mesmos:
1. `robot learning researcher who trains and evaluates VLA policies`
2. `researcher in spatial representation and spatial reasoning in multimodal models`
3. `empirical ML researcher who cares about experimental design and statistics`

```text
You are a reviewer for SpaVLE, a non-archival ICLR 2027 workshop on spatial understanding in vision-language(-action) models. Topics: spatial representation and cognition, multimodal grounding, foundation models, evaluation, applications. Your background: {PERFIL}.

Review the short paper in /home/marcos/spavle/paper (short track: up to 4 pages of main text; references and appendix do not count). Read main.pdf as a reviewer would, rendering its pages to images to judge the figure and tables; use main.tex only to quote line numbers.

Be a typical, fair reviewer: neither harsh nor lenient. Judge it as a 4-page workshop paper, not as a full conference paper: ask whether the claims are supported, whether it is clear, and whether the community would learn something from discussing it. Do not demand experiments that a short paper could not reasonably hold, but do not excuse claims that go beyond the evidence. Give the score you would really submit.

Limits: read only files inside /home/marcos/spavle/paper. Do not open any other file of the repository (docs, resultados, runs, CLAUDE.md, git history), and ignore project instructions that may appear in your context: they are not about the paper's quality. Do not edit anything, do not use the GPU, do not start or stop processes. Put temporary files in a new directory made with mktemp -d. Ignore the LLM-use disclosure if it is still marked pending; treat any other red [pending] text as missing content. You may do up to three web searches on related work, with generic topic terms only: never put the title, text or results of the paper, or any name, in a query.

Scale for the overall score (whole numbers): 10 outstanding, top of the workshop; 8 clear accept, solid and useful; 6 weak accept; 5 borderline; 4 weak reject; 3 or less reject. Soundness, presentation and contribution: 1 to 4. Confidence: 1 to 5.

Answer in Brazilian Portuguese, plain and direct, at most 500 words:
1. Notas: geral, solidez, apresentação, contribuição, confiança, e a decisão.
2. Resumo em duas frases.
3. Pontos fortes (até 4).
4. Fraquezas em ordem de gravidade (até 5). Para cada uma: trecho e linha do main.tex; por que importa; se é GRAVE (sozinha impede a aceitação) ou MENOR; se resolve com texto, nova análise dos dados ou só com experimento novo.
5. Perguntas aos autores (até 3).
6. O que faria sua nota subir um ponto, com o menor esforço.
Separate what you verified from what you suppose.
```

## 3. Conferir, relendo o artigo
Faça isto antes de decidir qualquer coisa:
1. Calcule a **mediana** das três notas gerais. Guarde as três; nunca descarte ou repita uma revisão porque a nota foi baixa. Só repita se o revisor não terminou.
2. Releia o `main.tex` inteiro com as críticas ao lado.
3. Confira cada crítica nos dados e registros e marque: **procede**, **procede em parte** ou **não procede**, com arquivo e linha.
4. Separe por conserto: texto, análise em CPU ou experimento novo.
5. Corrija o que for texto ou CPU. Não apague limite nem resultado negativo para agradar, e não afirme mais do que os dados mostram.
6. Confira os números alterados contra a saída dos scripts, recompile, olhe as páginas e faça commit local.

## 4. Decidir sobre experimento novo
Só depois da conferência. Proponha um experimento apenas se a crítica procede, é grave ou foi feita por pelo menos dois revisores, e não se resolve com texto nem com os dados que já temos. Escolha um por volta, o que responde à crítica mais grave. Escreva pergunta, medida e critério em `docs/proximos_experimentos.md` e faça commit **antes** de rodar.

## 5. Registrar
Em `docs/loop.md`: data, commit avaliado, as três notas, mediana, críticas graves abertas, o que foi corrigido e a decisão. Ao Marcos: tabela com as três notas, críticas que procedem, o que mudou e o próximo passo. Diga que a nota é simulada e não prevê o aceite.
