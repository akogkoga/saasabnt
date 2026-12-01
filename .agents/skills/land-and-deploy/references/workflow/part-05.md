## Step 3.4: VERSION drift detection (workspace-aware ship)

Check that another workspace has not claimed this PR's VERSION since `/ship`.

```bash
[ -d "${GSTACK_ROOT:-/-}/bin" ]&&[ -d "$GSTACK_ROOT/lib" ]||{ _r=$(git rev-parse --show-toplevel 2>/dev/null)/.agents/skills/gstack;[ -d "$_r/bin" ]||_r=${CODEX_HOME:-~/.codex}/skills/gstack;[ -d "$_r/bin" ]||{ echo "gstack: no install found (tried $_r). Fix: ./setup --host codex from your gstack checkout; ./setup --status shows it.">&2;exit 1;};GSTACK_ROOT=$_r;}
BRANCH_VERSION=$(git show "$PR_HEAD:VERSION" 2>/dev/null | tr -d '\r\n[:space:]')
BASE_VERSION=$(git show "$BASE_SHA:VERSION" 2>/dev/null | tr -d '\r\n[:space:]')
QUEUE_JSON=$(bun run $GSTACK_ROOT/bin/gstack-next-version \
  --base "$BASE_BRANCH" \
  --exclude-pr "$PR_NUMBER" \
  --bump patch \
  --current-version "$BASE_VERSION" 2>/dev/null || echo '{"offline":true}')
NEXT_SLOT=$(echo "$QUEUE_JSON" | jq -r '.version // empty')
OFFLINE=$(echo "$QUEUE_JSON" | jq -r '.offline // false')
NO_VERSION=$(echo "$QUEUE_JSON" | jq -r '.no_version // false')
```

Use the existing conservative patch-level allocation; compare numeric version
components, not lexical strings. A missing/unparseable version on only one side is
unavailable, not green.

0. `NO_VERSION=true` (no configured version source, the same signal `/ship` reads):
   print `VERSION check: not applicable (<version_source.reason>)` and continue to
   Step 3.5. Never expect a version-prefixed title, CHANGELOG version header or tag.
1. `OFFLINE=true`, helper failure or invalid result: report VERSION check unavailable
   with the reason; continue to Step 3.5. CI's version gate is the backstop.
2. `BRANCH_VERSION >= NEXT_SLOT`: no drift; continue.
3. `BRANCH_VERSION < NEXT_SLOT`: **STOP** with "VERSION drift detected", both versions
   and instructions to rerun `/ship` from the feature branch. Its ALREADY_BUMPED path
   reconciles VERSION, package.json, CHANGELOG header and PR title together. Do NOT
   auto-bump or merge here: duplicate versions can overwrite another branch's release notes.

---

