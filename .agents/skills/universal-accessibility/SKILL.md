---
name: universal-accessibility
description: "Implementa e verifica acessibilidade de interfaces web. Ative para semântica, teclado, leitores de tela, contraste, foco ou movimento reduzido."
---
# universal-accessibility

## Ativação e objetivo

Implementa e verifica acessibilidade de interfaces web. Ative para semântica, teclado, leitores de tela, contraste, foco ou movimento reduzido. Permita operação e entendimento por diferentes modalidades e preferências.

## Workflow e boas práticas

1. Use semântica nativa antes de ARIA. Teste nomes, foco visível, ordem de tab, retorno do foco e recuperação de erros.
2. Verifique reflow e zoom, contraste nos estados reais, texto alternativo e alternativas a toque, arrasto e som.
3. Execute verificação automática quando disponível e percorra a tarefa principal por teclado e leitor de tela quando acessível.

## Antipadrões

Evite remover outline, usar `div` clicável como controle, anunciar cada frame ou tratar scanner como comprovação de conformidade.

## Exemplo técnico

Um diálogo modal conserva foco interno enquanto aberto, fecha com Escape e devolve o foco ao acionador quando ainda existir.

## Aceitação e checklist

- [ ] Fluxo crítico executável por teclado. Contraste, rótulos e limitações da validação estão registrados.
- [ ] Registre o cenário executado e a evidência de aceite.

## Compatibilidade e dependências opcionais

Use o fluxo com as ferramentas autorizadas do agente. O núcleo é independente de provedor. Recursos opcionais incluem Leitor de tela, axe-core e ferramenta de contraste.

Consulte [o guia complementar](references/guide.md) para aprofundar esta etapa quando a biblioteca local estiver acessível.
