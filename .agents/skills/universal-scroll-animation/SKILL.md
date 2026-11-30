---
name: universal-scroll-animation
description: "Implementa scroll-driven motion, parallax e narrativas com ScrollTrigger ou Lenis. Ative para cenas sincronizadas à rolagem e sequências com pinning."
---
# universal-scroll-animation

## Ativação e objetivo

Implementa scroll-driven motion, parallax e narrativas com ScrollTrigger ou Lenis. Ative para cenas sincronizadas à rolagem e sequências com pinning. Sincronize progressão visual ao scroll mantendo navegação nativa e leitura completa.

## Workflow e boas práticas

1. Escolha CSS scroll-driven para progresso simples com fallback por suporte. Use ScrollTrigger para sequência, reversão e pontos de entrada medidos.
2. Use Lenis apenas quando a suavização for requisito. Se combinar com ScrollTrigger, mantenha um único loop e remova listeners e triggers no teardown.
3. Meça antes e após fontes, mídia e resize. Em touch ou movimento reduzido, simplifique pinning e preserve âncoras.

## Antipadrões

Evite rolagem sequestrada, scroll horizontal compulsório e alturas fixas que invalidam conteúdo longo.

## Exemplo técnico

Para indicador de leitura, use `animation-timeline: scroll(root block)` dentro de `@supports` e teste saltos por âncora.

## Aceitação e checklist

- [ ] A ordem do conteúdo e o foco permanecem coerentes na ida, volta e em links profundos.
- [ ] Registre o cenário executado e a evidência de aceite.

## Compatibilidade e dependências opcionais

Use o fluxo com as ferramentas autorizadas do agente. O núcleo é independente de provedor. Recursos opcionais incluem CSS scroll-driven, GSAP ScrollTrigger e Lenis.

Consulte [o guia complementar](references/guide.md) para aprofundar esta etapa quando a biblioteca local estiver acessível.
