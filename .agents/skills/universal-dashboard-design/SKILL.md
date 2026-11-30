---
name: universal-dashboard-design
description: "Projeta dashboards, painéis SaaS e visualização de dados orientados a decisão. Ative para KPIs, filtros, tabelas, gráficos e fluxos operacionais."
---
# universal-dashboard-design

## Ativação e objetivo

Projeta dashboards, painéis SaaS e visualização de dados orientados a decisão. Ative para KPIs, filtros, tabelas, gráficos e fluxos operacionais. Ajude a identificar o que aconteceu, por quê e qual ação tomar.

## Workflow e boas práticas

1. Liste decisões e frequência de uso. Defina unidade, período, comparação, fonte e atualização para cada métrica.
2. Priorize tabela para consulta exata, gráfico para tendência e cartões apenas para síntese. Preserve filtros e ordenação com feedback explícito.
3. Modele zero, ausência de dado, dados desatualizados, carregamento, erro e permissão. Verifique densidade em larguras reais.

## Antipadrões

Evite KPIs sem período, gráficos que dependem de cor ou tooltip e animações que deslocam controles.

## Exemplo técnico

Um gráfico de receita exibe intervalo, unidade, denominador e tabela equivalente. O estado vazio de um filtro apresenta ação para limpar o filtro.

## Aceitação e checklist

- [ ] Métrica, atualização, estado e ação seguinte podem ser entendidos sem depender de cor ou hover.
- [ ] Registre o cenário executado e a evidência de aceite.

## Compatibilidade e dependências opcionais

Use o fluxo com as ferramentas autorizadas do agente. O núcleo é independente de provedor. Recursos opcionais incluem Tabela nativa e biblioteca gráfica existente quando fizer sentido.

Consulte [o guia complementar](references/guide.md) para aprofundar esta etapa quando a biblioteca local estiver acessível.
