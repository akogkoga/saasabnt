---
name: universal-visual-review
description: "Revisa acabamento visual, hierarquia, consistência e regressões responsivas. Ative para QA visual, screenshot ou comparação com referência."
---
# universal-visual-review

## Ativação e objetivo

Revisa acabamento visual, hierarquia, consistência e regressões responsivas. Ative para QA visual, screenshot ou comparação com referência. Produza achados reproduzíveis e ordenados pelo impacto na experiência.

## Workflow e boas práticas

1. Defina viewport, estado, dados e referência visual esperada. Capture evidência com fontes e conteúdo estabilizados.
2. Compare alinhamento, escala, densidade, consistência e legibilidade. Interaja com teclado e toque para observar estados ocultos na captura.
3. Registre impacto, passo, elemento, viewport, evidência e critério de correção. Diferencie análise estática de observação no navegador.

## Antipadrões

Evite avaliações genéricas, aprovar por uma captura de desktop ou ignorar diferenças úteis por causa da imagem de referência.

## Exemplo técnico

Em 390 px, abra o modal com teclado e documente o botão cortado com captura, seletor e condição de reprodução.

## Aceitação e checklist

- [ ] Achados têm localização e evidência. Áreas sem execução estão identificadas.
- [ ] Registre o cenário executado e a evidência de aceite.

## Compatibilidade e dependências opcionais

Use o fluxo com as ferramentas autorizadas do agente. O núcleo é independente de provedor. Recursos opcionais incluem Playwright ou ferramenta de captura já disponível.

Consulte [o guia complementar](references/guide.md) para aprofundar esta etapa quando a biblioteca local estiver acessível.
