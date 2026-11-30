# Modo: `office-hours` (Descoberta e Enquadramento)

Use antes de escrever código quando o usuário traz uma ideia nova, quer validar se vale construir ou precisa transformar um problema vago em um plano claro.

## 1. Coleta de contexto
- Leia os arquivos principais do repositório (README, estrutura de pastas, docs existentes) se houver um projeto aberto.
- Identifique o tipo de objetivo:
  - **Startup / Produto**: precisa validar dor real, público, urgência e diferencial.
  - **Builder / Ferramenta interna / Side project**: foco em clareza de uso, menor caminho útil e o que torna a solução genuinamente melhor que alternativas.

## 2. Diagnóstico por perguntas diretas
Faça perguntas curtas e concretas (agrupadas quando possível, sem questionário burocrático):
- **Dor real**: quem sofre com isso hoje e qual evidência concreta existe?
- **Status quo**: como essa pessoa resolve o problema hoje e o que falha nessa solução?
- **Usuário mais específico**: qual é o caso de uso inicial mais estreito que já entrega valor real?
- **Escopo mínimo verificável**: o que precisa existir na primeira versão para provar utilidade?
- **Restrições**: prazo, stack, dados sensíveis, integrações obrigatórias.

## 3. Desafio de premissas
- Liste 2 a 4 premissas ocultas no pedido original.
- Aponte onde o problema pode ser resolvido reaproveitando algo já existente no projeto ou com uma abordagem mais simples.

## 4. Geração de alternativas
Apresente de 2 a 3 caminhos distintos (ex.: solução mínima imediata, solução estruturada, solução alternativa sem nova infraestrutura), comparando:
- esforço estimado,
- risco principal,
- valor entregue na primeira entrega.

Inclua sempre uma **Recomendação** explícita.

## 5. Síntese (Design Doc enxuto)
Quando o usuário aprovar a direção, consolide em um resumo objetivo (ou arquivo no workspace, se autorizado):
- Problema e público-alvo
- Premissas validadas e fora de escopo explícito
- Arquitetura ou fluxo escolhido
- Critérios objetivos de sucesso para a v1
- Próximo passo recomendado (`plan-ceo`, `plan-eng` ou implementação direta)
