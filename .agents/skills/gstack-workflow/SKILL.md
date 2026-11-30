---
name: gstack-workflow
description: Fluxo estruturado de engenharia de produto e software adaptado do gstack para qualquer agente. Use para enquadrar ideias (office-hours), revisar escopo e arquitetura (plan-ceo, plan-eng), revisar diffs (review), investigar bugs por causa raiz (investigate), rodar QA (qa), preparar entregas (ship), auditar segurança (cso) ou gerar retrospectivas (retro).
license: MIT
---

# Fluxo de Engenharia gstack (Portável)

Adaptação portátil em Markdown dos fluxos centrais de [garrytan/gstack](https://github.com/garrytan/gstack/tree/db745675bdf9f575276db2dcd132d3c047218a12), sem acoplamento a binários, telemetria, hooks ou ferramentas exclusivas de um host.

## Princípios de trabalho

1. **Pesquise antes de construir**: inspecione o código existente, convenções do repositório e padrões já estabelecidos antes de propor código novo.
2. **Soberania do usuário**: análises e recomendações não substituem decisão de produto ou escopo. Pare em decisões irreversíveis, ambíguas ou fora do escopo pedido.
3. **Evidência antes de conclusão**: cite arquivo, símbolo, comando e saída observada. Nunca marque algo como verificado sem executar ou apontar o que ficou pendente.
4. **Carregamento seletivo**: leia apenas o guia de `references/` correspondente ao modo ativo. Não carregue todos os modos de uma vez.

## Roteamento por intenção

Escolha um modo e abra somente o arquivo correspondente em `references/`:

| Intenção do usuário | Modo | Referência |
|---|---|---|
| Ideia nova, brainstorm, validar se vale construir, enquadrar problema | `office-hours` | [references/office-hours.md](references/office-hours.md) |
| Estratégia, escopo, ambição de produto, revisão de plano de negócio | `plan-ceo` | [references/plan-ceo-review.md](references/plan-ceo-review.md) |
| Revisão de arquitetura, fluxos de dados, falhas, bordas e plano de testes | `plan-eng` | [references/plan-eng-review.md](references/plan-eng-review.md) |
| Revisão de código, diff de branch/PR, checagem pré-merge | `review` | [references/review.md](references/review.md) |
| Bug, erro, comportamento quebrado, causa raiz desconhecida | `investigate` | [references/investigate.md](references/investigate.md) |
| Testar fluxos, encontrar e corrigir defeitos, validar entrega | `qa` | [references/qa.md](references/qa.md) |
| Preparar release, revisar branch, testes, docs, commits e PR/push | `ship` | [references/ship.md](references/ship.md) |
| Auditoria de segurança, OWASP, superfície de ataque, vulnerabilidades | `cso` | [references/cso.md](references/cso.md) |
| Retrospectiva de engenharia a partir do histórico Git | `retro` | [references/retro.md](references/retro.md) |

Se a solicitação for simples (pergunta factual ou edição pequena já bem definida), responda ou execute diretamente sem impor um fluxo longo.

## Protocolo de decisão e segurança

- **Respeite o modo do executor**: em modo somente leitura ou planejamento, não modifique arquivos nem execute ações com efeito colateral externo.
- **Formato de decisão**: quando precisar de escolha do usuário, apresente (1) contexto em 1–2 frases, (2) explicação direta do impacto concreto, (3) uma recomendação explícita (`Recomendação: ...`) e (4) opções objetivas (`A`, `B`, `C`).
- **Ações sensíveis**: nunca faça `git push`, publicação, deleção destrutiva ou envio externo sem autorização explícita do usuário na sessão.
- **Ferramentas ausentes**: se um modo pedir navegador, testes ou CLI indisponíveis no ambiente, execute o que for verificável por código/terminal e declare explicitamente o que ficou sem verificação.

## Exemplo de uso

Pedido: *"Revise meu diff antes de abrir o PR e veja se deixei passar algum bug silencioso."*
Ação: abrir [references/review.md](references/review.md), inspecionar o diff em relação à branch base, classificar achados em correções seguras vs. decisões para o usuário, validar com testes disponíveis e encerrar com o status final.

## Critérios de conclusão

Ao encerrar qualquer modo, informe o resultado usando um dos quatro estados:

- **DONE**: concluído com evidências (arquivos, comandos e resultados observados).
- **DONE_WITH_CONCERNS**: concluído, listando riscos residuais ou verificações não executadas.
- **BLOCKED**: bloqueado; descreva o bloqueio, o que foi tentado e a recomendação.
- **NEEDS_CONTEXT**: faltam informações específicas; liste exatamente o que é necessário.

Escalone após 3 tentativas falhas na mesma hipótese ou diante de mudança sensível de segurança sem escopo confirmado.
