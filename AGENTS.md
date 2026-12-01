# AGENTS.md — saasabnt

## Ambiente Cloud (Codex Cloud + Antigravity Remote Agents)
- As skills do ecossistema compartilhado estão versionadas em `.agents/skills/` (origem `akogkoga/codex-cloud-ecosystem`, inventário em `.agents/skills/.ecosystem-sync.json`). Abra apenas as skills pertinentes e consulte suas referências conforme a etapa.
- Antes de trocar de provedor, confira a branch e o último commit. Registre o progresso em Git e use os recursos de nuvem disponíveis na sessão.
- Setup reproduzível do container: `bash scripts/codex-cloud-setup.sh`
- Manutenção de cache: `bash scripts/codex-cloud-maintenance.sh`
- No ambiente remoto, use `rg`, `git grep` e `universal-code-context` ou `mapear-evidencias` para análise estrutural. Use Playwright em modo headless quando estiver disponível.
- Nunca commite `.env*` reais, chaves privadas ou tokens; configure segredos nos painéis oficiais do provedor (**Codex Settings → Environments → Secrets** ou **Antigravity Customizations / Marketplace OAuth**).
