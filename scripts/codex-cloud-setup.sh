#!/usr/bin/env bash
# Script de Setup genérico, idempotente e seguro para ambientes Codex Cloud.
# Executado durante o provisionamento do container (com acesso à rede na fase de setup).
set -euo pipefail

echo "[codex-cloud-setup] Starting environment setup in $(pwd)"

# 1. Node.js dependencies
if [ -f "package.json" ]; then
  if [ -f "pnpm-lock.yaml" ] && command -v pnpm >/dev/null 2>&1; then
    echo "[codex-cloud-setup] Installing Node dependencies with pnpm..."
    pnpm install --frozen-lockfile || pnpm install
  elif [ -f "package-lock.json" ]; then
    echo "[codex-cloud-setup] Installing Node dependencies with npm ci..."
    npm ci --no-audit --no-fund || npm install --no-audit --no-fund
  elif [ -f "yarn.lock" ] && command -v yarn >/dev/null 2>&1; then
    echo "[codex-cloud-setup] Installing Node dependencies with yarn..."
    yarn install --frozen-lockfile || yarn install
  else
    echo "[codex-cloud-setup] Installing Node dependencies with npm install..."
    npm install --no-audit --no-fund
  fi
fi

# 2. Python dependencies
if [ -f "pyproject.toml" ] || [ -f "requirements.txt" ]; then
  if command -v uv >/dev/null 2>&1 && [ -f "pyproject.toml" ]; then
    echo "[codex-cloud-setup] Installing Python dependencies with uv..."
    uv sync || true
  elif command -v python3 >/dev/null 2>&1; then
    if [ ! -d ".venv" ]; then
      python3 -m venv .venv
    fi
    # shellcheck disable=SC1091
    source .venv/bin/activate
    python -m pip install --upgrade pip --quiet
    if [ -f "requirements.txt" ]; then
      pip install -r requirements.txt --quiet
    fi
    if [ -f "pyproject.toml" ]; then
      pip install -e ".[dev]" --quiet 2>/dev/null || pip install -e . --quiet || true
    fi
  fi
fi

# 3. Optional Playwright headless browser (enable by setting INSTALL_PLAYWRIGHT=1 in Cloud env vars)
if [ "${INSTALL_PLAYWRIGHT:-0}" = "1" ] && command -v npx >/dev/null 2>&1; then
  echo "[codex-cloud-setup] Installing Playwright Chromium headless..."
  npx --yes playwright install chromium || true
fi

# 4. Verify vendored portable skills
if [ -d ".agents/skills" ]; then
  SKILL_COUNT=$(find .agents/skills -maxdepth 2 -name "SKILL.md" | wc -l | tr -d ' ')
  echo "[codex-cloud-setup] Verified ${SKILL_COUNT} portable skills in .agents/skills/"
fi

echo "[codex-cloud-setup] Setup complete."
