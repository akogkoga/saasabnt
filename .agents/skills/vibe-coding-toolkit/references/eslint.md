# Quality gates ESLint

Este fluxo instala e mede; não inclui corrigir todas as violações, salvo pedido
explícito. Recursos prontos estão em [../assets/eslint](../assets/eslint).

1. Descubra gerenciador, versão de ESLint, scripts existentes, aliases TS,
   fontes, camada de apresentação, módulo de dados e adaptador de logs.
2. Os exemplos usam flat config de ESLint 9 com defineConfig/globalIgnores.
   Verifique que a versão concreta fornece essas APIs. Se estiver em ESLint 8
   ou anterior, apresente a migração necessária; não sobrescreva a configuração.
   Em versões mais novas, verifique compatibilidade e preserve a stack existente.
3. Copie byte a byte os três .cjs de assets/eslint/eslint-rules/. Adapte/mescle
   os exemplos .mjs no projeto sem apagar regras existentes. Descubra versões
   de dependências compatíveis; no caminho ESLint 9, use @eslint/js do mesmo
   major. typescript-eslint só se houver TypeScript; import-x e seu resolver
   apenas quando existir uma fronteira de imports a aplicar.
4. quality/max-lines usa o orçamento escolhido (padrão sugerido 350).
   quality/no-direct-console permite a exceção real do adaptador de log.
   quality/no-direct-data-access usa specifiers, nomes exportados e camadas reais;
   omita essa regra quando não existir módulo de dados.
5. Adapte globs, globals e ignores ao projeto. Em flat config, exceções off
   devem vir depois de blocos on. Em no-restricted-paths, except é relativo a
   from e não isenta o importador: reduza target quando necessário.
6. Preserve scripts existentes e adicione lint/lint:fix conforme necessário.
   O tier de tipos, se usado, fica separado do lint rápido/pre-commit. Não
   configure hooks do Claude no Codex.
7. Copie verify.mjs para uma pasta onde o import de eslint resolva a dependência
   do projeto. Execute `node verify.mjs ./eslint-rules/index.cjs` da raiz do
   projeto. São esperadas três linhas ': ok' e saída 0. Remova o arquivo
   temporário ou mantenha-o com finalidade explícita.
8. Rode lint e conte violações por regra. Zero violações permite error; uma
   regra com dívida pode começar em warn com baseline registrado, ou usar
   ignore explícito para poucos arquivos grandes. Preserve limites existentes;
   não aumente o orçamento para fazer passar. Documente a estratégia aplicada.

Reporte regras instaladas/omitidas, contagens, arquivos acima do limite,
severidades e comandos. A portabilidade foi validada estruturalmente; uma
instalação num projeto só está validada após executar seu verificador e lint.
