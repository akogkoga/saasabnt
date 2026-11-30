---
name: vibe-coding-toolkit
description: Use o Vibe Coding Toolkit no Codex para estruturar planos de implementação, revisões, sanitização de código, migração de avisos de lint, quality gates de ESLint e memória de projeto. Use quando o usuário pedir esses fluxos ou invocar o toolkit; não imponha o processo a pequenas edições comuns.
license: MIT
metadata:
  source: https://github.com/soumatheusgomes/vibe-coding-toolkit
  upstream-commit: 13add21194467dfd2fc5b408ddb3398d306a4c78
  adaptation: codex-local
---

# Vibe Coding Toolkit para Codex

Adaptação local independente do autor original. Preserve o objetivo e o escopo
pedido; aplique somente o fluxo pertinente. Leia o AGENTS.md do projeto-alvo,
identifique a stack e descubra comandos no manifesto, lockfile e configuração
de CI. Não execute exemplos que contenham campos ainda não preenchidos.

## Escolha do fluxo

- Pedido aberto ou planejamento: [references/planejamento.md](references/planejamento.md).
- Revisão de mudanças: [references/revisao.md](references/revisao.md).
- Sanitização, redução de avisos ou arquivos grandes: [references/qualidade.md](references/qualidade.md).
- Instalação das três regras ESLint: [references/eslint.md](references/eslint.md).
- Memória entre sessões e configuração de AGENTS.md: [references/memoria.md](references/memoria.md).
- Orquestração solicitada com subagentes: [references/paralelismo.md](references/paralelismo.md).

## Tradução para o Codex

AGENTS.md contém as instruções locais do projeto. SKILL.md contém procedimentos
reutilizáveis. O diretório desta skill é independente do diretório do
projeto-alvo; resolva seus recursos em relação a este SKILL.md.

Comandos /plugin, .claude/settings.json, hooks e nomes de agentes do Claude
não se tornam funcionalidades do Codex por troca de nomes. Use ferramentas
realmente disponíveis na sessão. Um papel de revisão é uma lente de análise,
não a garantia de um agente especializado já instalado.

Quando o usuário solicitar paralelismo e houver suporte, use as ferramentas
nativas de subagentes; se faltar suporte, faça as mesmas tarefas em sequência e
informe essa limitação. Não inicie outro CLI de IA como substituto automático.
Não exija subagentes para alterações comuns.

Um pedido apenas de planejamento ou revisão permanece nesse escopo. Um pedido
de implementação já autoriza o trabalho local correspondente; não acrescente
uma confirmação a cada etapa. Pergunte somente por uma decisão que mude o
resultado e não esteja resolvida na conversa.

## Evidências e conclusão

Contagens, diagnósticos e resultados vêm da execução atual. Distinga falha do
produto, falha prévia comprovada, ferramenta ausente e verificação não executada.
Resuma mudanças, resultados dos comandos pertinentes e pendências. Não declare
que instalou plugins, configurou hooks ou executou revisores independentes
quando apenas escreveu instruções.

Origem e licença: [references/origem.md](references/origem.md), [LICENSE](LICENSE).
