#!/usr/bin/env bash
# Script de Manutenção idempotente para containers em cache do Codex Cloud.
set -euo pipefail

echo "[codex-cloud-maintenance] Refreshing cached environment in $(pwd)"

if [ -f "package.json" ]; then
  if [ -f "pnpm-lock.yaml" ] && command -v pnpm >/dev/null 2>&1; then
    pnpm install --prefer-offline || pnpm install
  elif [ -f "package-lock.json" ]; then
    npm ci --prefer-offline --no-audit --no-fund || npm install --no-audit --no-fund
  else
    npm install --no-audit --no-fund
  fi
fi

if [ -d ".venv" ] && [ -f "requirements.txt" ]; then
  # shellcheck disable=SC1091
  source .venv/bin/activate
  pip install -r requirements.txt --quiet
fi

echo "[codex-cloud-maintenance] Maintenance complete."
