---
name: universal-motion-design
description: "Projeta movimento funcional em interfaces. Ative para definir timing, easing, coreografia, FLIP, springs ou transições de layout."
---
# universal-motion-design

## Ativação e objetivo

Projeta movimento funcional em interfaces. Ative para definir timing, easing, coreografia, FLIP, springs ou transições de layout. Use movimento para comunicar causa, continuidade, hierarquia ou resposta.

## Workflow e boas práticas

1. Especifique gatilho, mudança de estado, elemento que conduz a atenção, duração e comportamento ao interromper.
2. Use CSS para transições locais simples. Escolha Motion para estado e layout, GSAP para sequências coordenadas, ou WAAPI se o controle temporal couber nas APIs nativas.
3. Planeje a variante de movimento reduzido e mantenha os mesmos estados, ações e informação.

## Antipadrões

Evite animar toda mudança, encadear entradas por rotina ou atrasar interação até o fim da animação.

## Exemplo técnico

Teste um painel reversível a partir de `transition: opacity 160ms ease-out`; com movimento reduzido, confirme o estado final de imediato.

## Aceitação e checklist

- [ ] Interrupções, retorno rápido e movimento reduzido preservam continuidade e operação.
- [ ] Registre o cenário executado e a evidência de aceite.

## Compatibilidade e dependências opcionais

Use o fluxo com as ferramentas autorizadas do agente. O núcleo é independente de provedor. Recursos opcionais incluem CSS, WAAPI, Motion ou GSAP conforme o caso.

Consulte [o guia complementar](references/guide.md) para aprofundar esta etapa quando a biblioteca local estiver acessível.
