# Modo: `qa` (Testar → Corrigir → Verificar)

Use para validar o comportamento real de uma aplicação, API, CLI ou fluxo e corrigir defeitos encontrados (ou apenas reportar, quando o usuário pedir modo somente relatório / `qa-only`).

## 1. Seleção da superfície de teste
Identifique qual superfície precisa ser testada antes de agir:
- **Web/UI**: navegador/Playwright quando disponível no executor; se indisponível, valide build, testes de componente/E2E e declare o que ficou sem verificação visual.
- **API / Backend**: requisições reais ou testes de integração contra o serviço/handlers.
- **CLI / Scripts / Workers**: execução real com entradas válidas, inválidas e de borda.

Não assuma teste de navegador para um projeto puramente de API ou CLI.

## 2. Linha de base (QA Baseline)
- Defina os fluxos críticos do usuário e o que mudou recentemente.
- Execute os fluxos ponta a ponta observando erros de console, códigos HTTP, saída de terminal, estados vazios/erro e responsividade (quando aplicável).
- Registre cada defeito com: passos exatos de reprodução, resultado esperado, resultado observado e evidência.

## 3. Triagem
Classifique os achados por severidade:
- **Crítico**: bloqueia o fluxo principal, perde dados ou gera falha de segurança.
- **Alto**: quebra recurso importante ou gera comportamento incorreto visível.
- **Médio / Baixo**: degradação parcial, acabamento visual ou mensagem confusa.

Se o usuário pediu apenas relatório (`qa-only`), pare aqui e entregue o relatório priorizado.

## 4. Loop de correção (quando edição for autorizada)
Para cada defeito priorizado (do mais severo ao menos severo):
1. Reproduza e confirme a causa raiz.
2. Crie ou ajuste um teste de regressão antes ou junto da correção.
3. Aplique a correção mínima focada.
4. Reexecute o fluxo quebrado e a suíte de testes relevante.
5. **Autorregulação**: se a correção exigir mudança arquitetural ampla ou quebrar outras áreas, pare, relate o trade-off e peça confirmação ao usuário.

## 5. Passagem final e relatório
- Rode uma verificação final completa dos fluxos afetados.
- Entregue o relatório final listando: fluxos testados, bugs corrigidos (com evidência de re-teste), itens pendentes ou não testáveis no ambiente atual e status final.
