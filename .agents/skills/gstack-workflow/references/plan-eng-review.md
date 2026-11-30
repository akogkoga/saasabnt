# Modo: `plan-eng` (Revisão de Arquitetura e Engenharia)

Use para validar arquitetura, fluxos de dados, casos de borda, tratamento de falhas e plano de testes antes de implementar.

## 1. Gate de escopo (primeiro passo)
- Confirme o objetivo exato do plano e o limite de arquivos/módulos afetados.
- Se o escopo estiver ambíguo ou contraditório, pare e resolva com o usuário antes de detalhar a arquitetura.

## 2. Preferências de engenharia
- Prefira soluções simples, explícitas e fáceis de reverter; evite abstrações especulativas.
- Reutilize componentes e contratos existentes no repositório antes de criar novos.
- Falhas devem ser visíveis e tratáveis; nunca engula erros silenciosamente.
- Mantenha a superfície de mudança coesa e testável.

## 3. Passagem de revisão técnica
Cubra os 4 blocos abaixo de forma concreta, citando arquivos e módulos reais:

1. **Arquitetura e fluxo de dados**
   - Desenhe um diagrama ASCII curto do fluxo principal (entrada → validação → processamento → persistência/saída).
   - Verifique fronteiras entre módulos, acoplamento, concorrência e idempotência.
2. **Casos de borda e modos de falha**
   - Entradas vazias, inválidas, duplicadas, fora de ordem ou grandes demais.
   - Timeouts, falhas parciais, estado intermediário inconsistente e recuperação/rollback.
3. **Segurança, desempenho e observabilidade**
   - Validação de entrada, permissões, vazamento de segredos em logs.
   - Gargalos óbvios (N+1, bloqueio de I/O, crescimento sem limite de memória/disco).
   - Logs, métricas ou mensagens de erro suficientes para diagnosticar falhas em produção.
4. **Matriz de testes**
   - Liste exatamente quais testes unitários, de integração ou ponta a ponta provam o funcionamento e cobrem os casos de borda críticos.

## 4. Saída esperada
- Decisões técnicas recomendadas (com trade-offs quando houver alternativa real)
- Diagrama de fluxo
- Tabela de riscos/falhas e mitigação
- Plano de testes verificável
- Veredito de prontidão para implementação
