# AGENTS.md — saasabnt

## Ambiente Codex Cloud
- As 148 skills portáteis do ecossistema estão versionadas em `.agents/skills/` (sincronizadas de `akogkoga/codex-cloud-ecosystem`) com carregamento progressivo nativo.
- Setup reproduzível do container: `bash scripts/codex-cloud-setup.sh`
- Manutenção de cache: `bash scripts/codex-cloud-maintenance.sh`
- Use `rg`/`git grep` e as skills `universal-code-context` / `mapear-evidencias` para análise estrutural no Cloud.
- Use `playwright-cli` em modo headless quando `INSTALL_PLAYWRIGHT=1` estiver habilitado no ambiente.
- Nunca commite `.env*` reais, chaves privadas ou tokens; configure segredos apenas em **Codex Settings → Environments → Secrets**.
