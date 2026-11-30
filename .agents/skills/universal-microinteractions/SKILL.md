---
name: universal-microinteractions
description: "Desenha feedback de controles, gestos e mudanças de estado. Ative para hover, toque, foco, loading, erros, confirmação ou estados vazios."
---
# universal-microinteractions

## Ativação e objetivo

Desenha feedback de controles, gestos e mudanças de estado. Ative para hover, toque, foco, loading, erros, confirmação ou estados vazios. Torne entrada, processamento e resultado perceptíveis em cada modalidade de interação.

## Workflow e boas práticas

1. Mapeie idle, foco, pressed, busy, sucesso e erro conforme a ação. Separe prévia de confirmação.
2. Use eventos e elementos semânticos. Preserve rótulo, foco e espaço do controle durante processamento. Ofereça alternativa simples ao gesto.
3. Anuncie resultados assíncronos quando necessário e evite estados duplicados ou ações acidentais.

## Antipadrões

Evite explicar estado só por cor, exigir hover ou desabilitar controles sem indicar o motivo.

## Exemplo técnico

Num botão Salvar, mantenha o foco durante a requisição, mostre progresso no controle e anuncie a conclusão em um `role=status` já presente no DOM.

## Aceitação e checklist

- [ ] Teclado e toque fornecem o mesmo resultado. Erros indicam recuperação e cliques repetidos ficam previsíveis.
- [ ] Registre o cenário executado e a evidência de aceite.

## Compatibilidade e dependências opcionais

Use o fluxo com as ferramentas autorizadas do agente. O núcleo é independente de provedor. Recursos opcionais incluem CSS e API de eventos do projeto.

Consulte [o guia complementar](references/guide.md) para aprofundar esta etapa quando a biblioteca local estiver acessível.
