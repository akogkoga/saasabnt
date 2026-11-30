---
name: universal-webgl
description: "Planeja e implementa 3D web, shaders GLSL e partículas GPU. Ative para WebGL, Three.js, R3F ou cenas 3D que exigem orçamento de renderização."
---
# universal-webgl

## Ativação e objetivo

Planeja e implementa 3D web, shaders GLSL e partículas GPU. Ative para WebGL, Three.js, R3F ou cenas 3D que exigem orçamento de renderização. Crie uma cena com fallback visual e qualidade graduada por custo.

## Workflow e boas práticas

1. Defina câmera, interação, assets e limites de memória, DPR e draw calls. Use R3F se a cena precisar encaixar no ciclo React existente.
2. Use instancing para objetos repetidos e ajuste DPR, sombras e pós-processamento com medições. Em shader, separe tempo, viewport e parâmetros em uniforms.
3. Trate falha e perda de contexto, libere recursos sob sua responsabilidade e mantenha conteúdo e alternativa no DOM.

## Antipadrões

Evite um canvas por seção, material caro em toda a tela e recriar geometria ou uniforms a cada frame.

## Exemplo técnico

Para partículas, mova instâncias no vertex shader com `uTime` inicializado de uma única fonte e pare a atualização fora da viewport.

## Aceitação e checklist

- [ ] A cena recupera ou degrada com clareza. Celular mantém interação e conteúdo utilizáveis.
- [ ] Registre o cenário executado e a evidência de aceite.

## Compatibilidade e dependências opcionais

Use o fluxo com as ferramentas autorizadas do agente. O núcleo é independente de provedor. Recursos opcionais incluem Three.js, R3F, WebGL e profiler do navegador.

Consulte [o guia complementar](references/guide.md) para aprofundar esta etapa quando a biblioteca local estiver acessível.
