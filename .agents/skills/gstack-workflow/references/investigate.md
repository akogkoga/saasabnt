# Modo: `investigate` (Debugging Sistemático por Causa Raiz)

Use quando houver bug, erro, regressão ou comportamento inesperado cuja causa ainda não foi comprovada.

## Lei de Ferro
**Nenhuma correção sem investigação de causa raiz comprovada.** Não chute patches em cima de sintomas.

## Fase 1: Investigação da causa raiz
- Reproduza o erro ou leia o stack trace, logs e estado exato da falha.
- Identifique o que mudou recentemente (`git log`, `git diff`, dependências, configuração, ambiente).
- Rastreie o fluxo de dados da entrada até o ponto exato onde o estado diverge do esperado.

## Fase 2: Análise de padrão
- Compare o caso quebrado com um caso semelhante que funciona no mesmo repositório.
- Verifique se o problema é isolado ou se repete em outros pontos com o mesmo padrão.

## Fase 3: Teste de hipótese
- Formule uma hipótese explícita e falsificável: *"Se a causa for X, então ao observar/testar Y veremos Z."*
- Teste uma hipótese por vez com evidência mínima (log, teste focado, inspeção direta).
- **Regra das 3 tentativas**: se 3 hipóteses/tentativas consecutivas falharem em explicar ou resolver o problema, pare de tentar variações e escale para o usuário com o que foi descartado e o que falta investigar.

## Fase 4: Implementação focada
- Mantenha o escopo travado na causa raiz identificada; não misture refatorações paralelas.
- Escreva ou atualize um teste de regressão que falhe antes da correção e passe depois dela, sempre que o ambiente permitir.
- Aplique a menor correção limpa que elimina a causa raiz.

## Fase 5: Verificação e relatório
- Reexecute o cenário original e a suíte de testes relevante.
- Relate: sintoma, causa raiz comprovada (com arquivo/linha), correção aplicada, evidência de verificação e eventuais riscos residuais.
