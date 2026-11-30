# Modo: `ship` (Fluxo de Entrega e Release)

Use para levar uma branch pronta até a entrega com rigor de verificação, commits limpos e documentação sincronizada.

## 1. Pré-voo
- Verifique branch atual, estado do workspace (`git status`), commits pendentes e branch base (`main`/`master` ou indicada).
- Nunca trabalhe diretamente com alterações destrutivas sem confirmação.

## 2. Sincronização e revisão
- Verifique se a branch está atualizada em relação à branch base (só execute `fetch`/`merge`/`rebase` se o usuário autorizou operações de rede ou escrita Git).
- Faça uma revisão final do diff (mesmos critérios de `references/review.md`) buscando bugs silenciosos, segredos acidentais ou arquivos temporários.

## 3. Auditoria de testes e documentação
- Execute a suíte de testes, build e linters configurados no projeto.
- **Regra de congelamento**: qualquer edição feita após os testes invalida o resultado anterior e exige nova execução dos testes.
- Verifique se README, CHANGELOG, docs de API ou listas de pendências (`TODOS.md`) precisam refletir a mudança entregue.

## 4. Organização de commits
- Agrupe mudanças em commits coesos e bissectáveis quando houver múltiplos temas independentes, com mensagens claras descrevendo o *porquê*.
- Não inclua arquivos de scratch, credenciais ou artefatos gerados indevidamente.

## 5. Gate de verificação antes de publicar
Antes de qualquer `git push`, criação de tag, release ou PR:
- Confirme que todos os testes relevantes passaram na revisão exata que será enviada.
- Apresente um resumo objetivo do que será publicado (branch, commits, arquivos tocados, resultados dos testes, pendências).
- **Só execute `git push` ou abra PR com autorização explícita do usuário.**

## 6. Relatório final
Entregue o resumo da entrega: revisão/commit, evidência dos testes, docs atualizados e próximos passos (ou link do PR, se criado).
