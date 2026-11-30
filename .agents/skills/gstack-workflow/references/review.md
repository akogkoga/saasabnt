# Modo: `review` (Revisão de Código Pré-Landing)

Use para revisar mudanças locais, diffs de branch ou pull requests antes de integrar.

## 1. Contexto do diff
- Identifique a branch atual, a branch base e os arquivos alterados (`git status`, `git diff <base>...HEAD` ou arquivos indicados).
- Se não houver mudanças ou o alvo não estiver claro, confirme com o usuário qual intervalo revisar.

## 2. Passagem crítica de revisão
Inspecione o diff priorizando defeitos reais sobre preferência estilística:
- **Corretude lógica**: condições invertidas, off-by-one, estados nulos/vazios, race conditions, falhas silenciosas.
- **Contratos e regressões**: quebra de API, tipos, migrações, compatibilidade retroativa, efeitos colaterais em chamadores existentes.
- **Segurança**: injeção, bypass de autorização, exposição de segredos, validação ausente em fronteiras externas.
- **Testes**: comportamento novo ou corrigido sem teste correspondente, ou testes frágeis que não provam o requisito.
- **Código duplicado e slop**: trechos redundantes, código morto, comentários enganosos ou logs de depuração esquecidos.
- **Documentação obsoleta**: README, comentários ou contratos que deixaram de refletir o código alterado.

## 3. Classificação (Fix-First quando edição for permitida)
Para cada achado, cite arquivo, linha/símbolo, impacto e classifique:
- **AUTO-FIX** (apenas se o usuário autorizou editar): correções mecânicas, seguras e sem ambiguidade de produto (ex.: bug óbvio, typo em símbolo, import morto, teste faltante direto).
- **ASK**: mudanças de comportamento, trade-offs arquiteturais, alterações de escopo ou riscos de compatibilidade que exigem decisão do usuário.

Se o executor estiver em modo somente leitura ou o usuário pediu apenas revisão, não aplique edições; reporte os achados ordenados por severidade (`Crítico`, `Alto`, `Médio`, `Baixo`).

## 4. Verificação
- Confirme que toda alegação foi verificada no código real (nunca assuma comportamento de funções não lidas).
- Se aplicou correções, rode os testes/linters disponíveis e re-verifique o diff final.
- Encerre com resumo objetivo dos achados, correções aplicadas, pendências e status final.
