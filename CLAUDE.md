# SpaVLE: direção do erro em VLAs

Pesquisa para o SpaVLE @ ICLR 2027 (prazo 25/01/2027). Pergunta central (desde 23/12/2026): de onde vem a direção do erro em VLAs? Muda-se uma coisa por vez, principalmente a câmera, e vê-se se a mancha de erros acompanha.

## O que ler
- Sempre: `docs/plano.md` (plano em vigor, critérios de decisão e estado atual).
- Sob demanda: `docs/referencia/01_tese_e_proximos_passos.md` (geometria, métricas, modelos) e `02_trabalhos_relacionados.md`.
- `docs/referencia/03_fichas_30_papers.md` tem cerca de 290 KB: nunca leia inteiro. Busque pelo ID do arXiv.
- Se o plano e a referência divergirem, vale o plano. Se o código ou o simulador contradisserem os dois, vale o que eles mostrarem; registre a diferença no plano.

## Subagentes
O Marcos autoriza usar subagentes neste repositório, sem perguntar, quando isso economizar tokens da conversa principal.
- **Use** quando a tarefa gera muita leitura e a resposta é curta: consultar as fichas, explorar o código do LIBERO, OpenVLA ou LIBERO-Plus, investigar logs longos, pesquisar na literatura.
- **Não use** para tarefa pequena, edição pontual ou algo já lido na conversa: cada subagente começa do zero e pode gastar mais do que economiza.
- No pedido, diga o objetivo, os caminhos exatos e o formato da resposta. Peça só a conclusão, com arquivo e linha, sem colar trechos longos.
- Use um modelo mais barato para busca e leitura simples.
- Decisões, critérios e interpretação dos resultados ficam na conversa principal. Confira na fonte os números que entrarem no plano ou no paper.
- Só um processo usa a GPU por vez. Subagentes não iniciam execuções na GPU.

## Economia de tokens
- Mande a saída de comandos longos para um arquivo em `runs/` e leia só o fim ou o trecho com erro.
- Resuma dados com script; não imprima tabelas de passos na conversa.

## Regras do experimento
1. Não mude critérios de decisão depois de ver os dados. Se um parecer errado, avise antes de rodar.
2. Guarde todos os resultados, inclusive negativos e falhas. Dado que faltou fica marcado como ausente, com o motivo.
3. Pergunte ao Marcos antes de treinar, apagar resultados, publicar (inclui `git push`) ou trocar de modelo. Exceção: os treinos permitidos no loop autônomo, abaixo.
4. Toda execução registra modelo, checkpoint, commit, configuração e semente.
5. Ao fim de cada passo, atualize "Estado atual" em `docs/plano.md`.

## Loop autônomo do artigo (aprovado em 27/12/2026, até 15/01/2027)
Rodar, revisar e melhorar o artigo até a condição de parada em `docs/loop.md`. A conversa principal lê esse arquivo ao começar e ao retomar, e o atualiza a cada volta. Subagentes revisores não o abrem.
- **Revisão:** sempre pela skill `revisor`, com três revisores novos e a mediana das notas.
- **Experimento novo:** só depois da revisão e de reler o artigo com as críticas, conferindo-as nos dados. Nunca antes, e no máximo um por volta.
- **Pode sem perguntar:** até 6 treinos novos com π0.5 ou SmolVLA, testes, análises, edição do rascunho e commit local.
- **Pergunte antes:** push, envio, apagar resultados, gastar dinheiro, outro modelo, mudar a tese ou o título.
- Uma semente nova entra junto com a antiga; não a substitui. Relate todas as notas e todos os resultados, não só os melhores.
- Não esconda limites nem exagere conclusões para subir a nota.
- O rascunho é apoio: a versão final é escrita pelo Marcos.

## Onde fica cada coisa
- Resultados, vídeos e logs: `runs/<fase>/<passo>/`, fora do git. Nada importante em `/tmp`.
- Resumos que sustentam decisões (tabelas e gráficos): `resultados/`, no git.
- LIBERO e LIBERO-Plus conflitam: use ambientes separados.
