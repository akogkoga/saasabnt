---
name: universal-creative-web
description: "Projeta experiências web autorais e imersivas combinando DOM, canvas, som opcional e movimento. Ative para direção de arte interativa ou narrativa experimental."
---
# universal-creative-web

## Ativação e objetivo

Projeta experiências web autorais e imersivas combinando DOM, canvas, som opcional e movimento. Ative para direção de arte interativa ou narrativa experimental. Transforme uma ideia em uma interação que funcione também com hardware ou preferências restritivas.

## Workflow e boas práticas

1. Esboce a progressão narrativa e escolha uma interação que sustente o conceito. Prototipe com elementos DOM antes de decidir por canvas.
2. Mantenha conteúdo, ações e teclado no DOM. Carregue efeitos pesados por necessidade e ofereça um frame estático coerente.
3. Teste toque, navegação sem ponteiro e retomada após troca de aba. Delimite o orçamento de textura, fontes e imagens.

## Antipadrões

Evite cursor customizado que esconda affordances, efeitos em todas as seções e dependências grandes para um efeito trivial.

## Exemplo técnico

Use imagem estática e título no primeiro frame. Inicialize a camada de partículas somente quando a seção entra na viewport e suspenda quando sair.

## Aceitação e checklist

- [ ] A narrativa é legível em celular, com movimento reduzido e quando o efeito falha.
- [ ] Registre o cenário executado e a evidência de aceite.

## Compatibilidade e dependências opcionais

Use o fluxo com as ferramentas autorizadas do agente. O núcleo é independente de provedor. Recursos opcionais incluem Canvas, PixiJS, Three.js, GSAP ou APIs nativas.

Consulte [o guia complementar](references/guide.md) para aprofundar esta etapa quando a biblioteca local estiver acessível.
