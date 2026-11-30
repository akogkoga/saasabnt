---
name: universal-animation-performance
description: "Perfila custo de animações, scroll e renderização. Ative para jank, quedas de frame, canvas lento ou validação em hardware modesto."
---
# universal-animation-performance

## Ativação e objetivo

Perfila custo de animações, scroll e renderização. Ative para jank, quedas de frame, canvas lento ou validação em hardware modesto. Reduza trabalho por frame com evidência medida no cenário crítico.

## Workflow e boas práticas

1. Meça uma interação representativa e identifique custo de JavaScript, layout, paint, composição e GPU.
2. Prefira transform e opacity nos casos adequados. Agrupe leituras e escritas de layout, evite camadas permanentes e pause loops fora da tela.
3. Teste com CPU limitada ou dispositivo real, inclusive movimento reduzido. Registre configuração e o antes e depois.

## Antipadrões

Evite atribuir a todo frame um orçamento universal, aplicar will-change global e declarar aceleração com base apenas na propriedade CSS.

## Exemplo técnico

Se um gráfico com canvas fica lento, reduza DPR e custo de pós-processamento, então refaça o mesmo trace com dados equivalentes.

## Aceitação e checklist

- [ ] Traços comparáveis mostram que a ação crítica cabe no orçamento definido para o dispositivo alvo.
- [ ] Registre o cenário executado e a evidência de aceite.

## Compatibilidade e dependências opcionais

Use o fluxo com as ferramentas autorizadas do agente. O núcleo é independente de provedor. Recursos opcionais incluem DevTools Performance, profiler React ou medição de GPU.

Consulte [o guia complementar](references/guide.md) para aprofundar esta etapa quando a biblioteca local estiver acessível.
