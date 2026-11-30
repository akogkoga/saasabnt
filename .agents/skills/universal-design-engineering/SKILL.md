---
name: universal-design-engineering
description: "Coordena intenção visual, arquitetura de interface e entrega verificável. Ative para projetos de interface que exigem decisões conjuntas de design e implementação."
---
# universal-design-engineering

## Ativação e objetivo

Coordena intenção visual, arquitetura de interface e entrega verificável. Ative para projetos de interface que exigem decisões conjuntas de design e implementação. Preserve a linguagem existente e traduza o objetivo do produto em decisões implementáveis.

## Workflow e boas práticas

1. Localize rotas, componentes, tokens e estados existentes. Defina público, ação principal e restrições do projeto.
2. Especifique hierarquia, grade, conteúdo, estados e comportamento responsivo. Vincule cada exceção de token a uma necessidade concreta.
3. Implemente uma fatia representativa e verifique a ação principal em tela estreita, tela larga e teclado.

## Antipadrões

Evite trocar a pilha visual para resolver um ajuste local, criar tokens sem papel semântico ou esconder decisões com componentes genéricos.

## Exemplo técnico

Para um feed de alertas, represente severidade por ícone e texto, preserve ordem cronológica e mantenha o CTA alinhado ao evento correspondente.

## Aceitação e checklist

- [ ] Hierarquia, estados, navegação e comportamento responsivo estão verificáveis no fluxo principal.
- [ ] Registre o cenário executado e a evidência de aceite.

## Compatibilidade e dependências opcionais

Use o fluxo com as ferramentas autorizadas do agente. O núcleo é independente de provedor. Recursos opcionais incluem CSS do projeto e ferramentas de inspeção disponíveis.

Consulte [o guia complementar](references/guide.md) para aprofundar esta etapa quando a biblioteca local estiver acessível.
