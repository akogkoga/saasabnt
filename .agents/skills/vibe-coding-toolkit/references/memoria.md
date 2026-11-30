# Memória de projeto no Codex

Quando solicitada, prepare docs/agent-memory/INSTRUCTIONS.md, MEMORY.md e notas
por tópico, ou reutilize o local escolhido pelo usuário. Adicione ao AGENTS.md
uma instrução em linguagem natural para ler as instruções e o índice ao iniciar
o trabalho e consultar notas pertinentes. Preserve instruções existentes; uma
linha @arquivo do Claude não equivale a uma instrução de leitura no Codex.

O índice liga notas com fatos que evitam reaprender decisões difíceis, regras
de negócio invisíveis no código e feedback útil. Não registre segredos, logs
inteiros ou fatos facilmente reconstruídos do código. Registre somente o que
será útil fora da sessão atual.

Use notas com nome, descrição e tipo (feedback, architecture, business-rule ou
reference), referências à evidência e data de atualização quando pertinente.
130 linhas não vazias é um orçamento inicial do índice, ajustável ao projeto.

Antes de remover entradas antigas, deduplique no destino de longo prazo,
escreva a nota e leia de volta. Sem confirmação de leitura, preserve a origem.
Se não houver wiki/cofre disponível, use arquivos locais e descreva esse limite;
não instale Obsidian ou um conector para completar automaticamente o fluxo.

Um modelo de contexto do projeto está em
[../assets/AGENTS.md.template](../assets/AGENTS.md.template). Preencha comandos a
partir do projeto, remova campos não aplicáveis e mescle se AGENTS.md existir.
