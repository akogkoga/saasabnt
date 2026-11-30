---
name: universal-code-context
description: Localize símbolos, chamadores e dependências, analise impacto de mudanças e recupere contexto de repositórios com MCP, CLI ou Git. Use quando a tarefa exigir rastreamento de fluxo, referências verificáveis ou um recorte de código para outro agente.
---

# Contexto técnico de código

1. Identifique a raiz Git e o worktree que a tarefa realmente usa.
2. Use o MCP `code-context` se estiver conectado. Chame `find_code` com a função, classe ou termo concreto. No terminal, execute `contextctl find TERM --project /raiz/do/projeto`.
3. Abra apenas os caminhos e linhas relevantes. Para análise de impacto, quando o Codebase Memory estiver disponível, siga os chamadores no grafo e confira os arquivos afetados no worktree.
4. Registre a origem e a revisão Git para transferir a evidência. Separe referências verificadas de relações possíveis, como chamadas dinâmicas.
5. Para um recorte portátil, use `pack_sources` ou `contextctl pack` com arquivos selecionados. Para logs volumosos, use Context Mode quando estiver disponível e recupere apenas os trechos necessários.

Se a CLI portátil estiver fora do PATH, procure `~/.code-context/contextctl`. Quando grafo e CLI estiverem indisponíveis, use `git grep -n -F` com uma consulta literal no checkout correto. Atualize índices apenas quando solicitado ou necessário. Autorize e escolha os arquivos antes de empacotar.

## Aceite

- Cada achado aponta para arquivo e linha ou símbolo verificável.
- O contexto pertence ao checkout consultado. Mudanças recentes no worktree foram conferidas.
- Saídas e recortes incluem somente o necessário para a tarefa.

Para escolher outro backend, configurar MCP ou anexar evidência a uma tarefa ORQ, consulte o guia local em `~/.code-context/README.md`.
