# Revisão

Determine o diff e sua base: PR, branch ou mudanças locais conforme solicitado.
Leia código adjacente e chamadores necessários para avaliar a mudança.

Aplique lentes relevantes: comportamento e tratamento de erros, segurança,
tipos e concorrência, regras do framework e acessibilidade. Não invente uma
lente de frontend para um diff que só toca backend.

Se a revisão independente com subagentes foi solicitada e está disponível,
forneça o mesmo diff e contexto a cada revisor, com lentes separadas. Caso
contrário, faça passagens sequenciais e não as descreva como independentes.

Cada achado precisa de arquivo e linha, gravidade, cenário concreto de falha e
impacto. Confirme achados no código, remova duplicatas e alegações já tratadas.
Ordene por impacto; recomendações de estilo não são automaticamente bugs.
Revise somente quando esse for o pedido; corrija quando correções estiverem
no escopo. Reporte ausência de achados e lacunas de cobertura com precisão.
