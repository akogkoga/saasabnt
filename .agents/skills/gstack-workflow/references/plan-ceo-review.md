# Modo: `plan-ceo` (Revisão de Produto e Escopo)

Use para desafiar a ambição, o escopo e o valor de produto de um plano antes de congelar a arquitetura.

## 1. Auditoria prévia
- Leia o plano atual e inspecione os trechos relevantes do código existente.
- Verifique se há dívida conhecida, tarefas pendentes (`TODOS.md` ou equivalente) ou impacto em UI/UX que exija atenção.

## 2. Desafio nuclear de escopo
Antes de aceitar o plano como está, responda:
1. **Premissa**: estamos resolvendo o problema certo ou apenas um sintoma?
2. **Alavancagem do existente**: o que no repositório já resolve parte disso?
3. **Estado ideal**: qual seria a experiência "10x" para o usuário final e o que nos separa dela?

## 3. Seleção explícita de modo de escopo
Confirme com o usuário (com recomendação) em qual modo revisar o plano:
- **EXPANSION**: buscar a versão mais ambiciosa e completa dentro de limites sensatos.
- **SELECTIVE EXPANSION**: manter a base do plano e avaliar expansões pontuais de alto retorno.
- **HOLD SCOPE**: manter exatamente o escopo proposto, removendo ambiguidades e riscos.
- **SCOPE REDUCTION**: cortar ao mínimo indispensável para entregar rápido e validar.

## 4. Revisão direcionada
Avalie o plano nos eixos relevantes ao modo escolhido:
- Clareza de valor para o usuário final (fluxo ponta a ponta, não só internals).
- Decisões de escopo explícitas: o que entra agora vs. o que vai para backlog/deferral.
- Riscos de produto, adoção, migração de dados e compatibilidade retroativa.
- Interrogação temporal: o que pode quebrar em 1 semana, 1 mês ou quando o volume crescer 10x?

## 5. Saída esperada
Entregue um bloco estruturado:
- **Modo escolhido** e justificativa
- **Premissas confirmadas ou revisadas**
- **Escopo aceito** (o que entra neste ciclo)
- **Itens adiados** (para backlog / `TODOS.md`)
- **Riscos e decisões em aberto** que exigem resposta do usuário
