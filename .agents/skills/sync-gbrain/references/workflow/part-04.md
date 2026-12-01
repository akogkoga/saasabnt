## Step 3.5: Call-graph health check (offer `--dream`)

`gbrain code-callers` / `code-callees` (who-calls-this / what-this-calls) return
`count: 0` until a `gbrain dream` cycle runs the `resolve_symbol_edges` phase for
this source — not done by the code import in Step 2.

**One hard prerequisite:** building a call graph requires this source's active
**schema pack to extract code symbols** (the `extract_atoms` phase). On a pack
that doesn't declare it (e.g. `gbrain-base` / `gbrain-base-v2`), a `dream` cycle
completes but `resolve_symbol_edges` matches nothing — the graph stays empty no
matter how many times you run it. So "build the call graph" is only meaningful on
a code-aware pack. The `--dream` stage detects this and reports it honestly
(a WARN row) rather than claiming a build that didn't happen. `code-def` /
`code-refs` need the same symbol extraction; they are NOT free "direct lookups"
on a non-code-aware pack.

A source can also hold no code pages at all while reporting a healthy page count
(a source added outside gstack syncs with gbrain's default markdown strategy).
On gbrain 0.60 or later, `code-def` for a symbol that cannot exist answers
`.status`: `ready` (the source holds code), `out_of_scope` (it holds none, so
`--dream` cannot help), or nothing usable on older gbrain or an error.

Detect whether this source's call graph is built via doctor's `cycle_freshness`
check, matching the cwd `SOURCE_ID` literally. `doctor --fast` skips the DB
checks that carry it, so this reads `--scope=brain` (DB checks, no skill walk):

```bash
[ -d "${GSTACK_ROOT:-/-}/bin" ]&&[ -d "$GSTACK_ROOT/lib" ]||{ _r=$(git rev-parse --show-toplevel 2>/dev/null)/.agents/skills/gstack;[ -d "$_r/bin" ]||_r=${CODEX_HOME:-~/.codex}/skills/gstack;[ -d "$_r/bin" ]||{ echo "gstack: no install found (tried $_r). Fix: ./setup --host codex from your gstack checkout; ./setup --status shows it.">&2;exit 1;};GSTACK_ROOT=$_r;}
SOURCE_JSON=$(bun run $GSTACK_ROOT/bin/gstack-gbrain-read-capability.ts --source-only 2>/dev/null)
SOURCE_ID=$(printf '%s' "$SOURCE_JSON" | jq -er 'if .status=="source" then .source_id else empty end' 2>/dev/null)
CYCLE=unknown
CYCLE_WHY=""
if [ -n "$SOURCE_ID" ]; then
  # doctor exits 1 when any check fails; its JSON report is still complete.
  CYCLE=$(gbrain doctor --json --scope=brain 2>/dev/null \
    | jq -er --arg id "$SOURCE_ID" '
        if type!="object" or has("error") then "unknown"
        else ([.checks[]? | select(.name=="cycle_freshness")][0]) as $c
          | if $c == null then "unexposed"
            elif $c.status=="ok" then "completed"
            else ((($c.message // "") / "; ") | map(select(index("\u0027" + $id + "\u0027"))) | .[0] // "") as $i
              | if ($i | index("never completed")) then "never"
                elif ($i | index("last cycled")) then "completed"
                else "unknown" end end end' 2>/dev/null || echo unknown)
  if [ "$CYCLE" = unexposed ]; then CYCLE=unknown; CYCLE_WHY="installed gbrain does not expose cycle_freshness"; fi
fi
# index() = literal substring (NOT test() regex), matching the lib reader in
# readCycleStatus(). A fail/warn that doesn't name this source → "unknown"
# (don't mask other-source failures).
echo "call graph for $SOURCE_ID: $CYCLE${CYCLE_WHY:+: $CYCLE_WHY}"
CODE_SCOPE=unknown
if [ -n "$SOURCE_ID" ]; then
  CODE_SCOPE=$(gbrain code-def ZzzGstackProbeSymbolThatCannotExist --source "$SOURCE_ID" --limit 1 2>/dev/null \
    | sed -n '/^[[:space:]]*{/,$p' | jq -r '.status // "unknown"' 2>/dev/null || echo unknown)
  case "$CODE_SCOPE" in ready|out_of_scope) ;; *) CODE_SCOPE=unknown ;; esac
fi
echo "code scope for $SOURCE_ID: $CODE_SCOPE"
```

If `CODE_SCOPE == out_of_scope`, do not offer a build: report "this source holds
no code pages (it syncs with gbrain's markdown strategy), so a call-graph build
cannot help; re-sync it with `gbrain sync --strategy code --source <id>` to index
its code" and continue to Step 4.

If `CYCLE == never` AND `CODE_SCOPE` is `ready` or `unknown` AND the user did NOT
pass `--dream`/`--full` AND Step 3 `PAGES > 0`, AskUserQuestion via the format in
the preamble:

> D2 — This repo's call graph isn't built. Build it now?
>
> ELI10: `gbrain code-callers`/`code-callees` (who calls this function / what it
> calls) return nothing until the `resolve_symbol_edges` phase runs for this
> source. `gbrain dream --source <this source> --phase resolve_symbol_edges`
> runs only that phase (scoped to this worktree's code, takes a few minutes,
> not the full ~35-minute maintenance cycle). It only produces a graph if this
> source's schema pack extracts code symbols; if it doesn't, the run completes
> but the graph stays empty and the dream row will say so.
>
> Recommendation: A — call-graph queries return 0 until this runs, and the code
> index is already populated. If A comes back as a WARN ("pack does not extract
> code symbols"), the fix is a code-aware schema pack, not re-running dream.
>
> Note: options differ in kind, not coverage — no completeness score.
>
> A) Run /sync-gbrain --dream now (recommended)
> B) Skip — I'll run it later

If A: re-invoke the orchestrator with `--dream --code-only` (skips memory +
brain-sync; the dream stage still runs because it's gated on `--dream`). Then
report the dream stage's ACTUAL row — `OK call graph built (N edges)` vs a
`WARN` that names why the graph is still empty (non-code-aware pack, missing
embedding key, or 0 edges matched). Do not claim success on a WARN.
If B: continue to Step 4 with the call-graph-not-built state recorded for the
verdict.

If `CYCLE == completed` or `unknown`, do not prompt — but note `completed` means
only that a cycle has run, not that edges exist (a non-code-aware pack reports
`completed` with an empty graph). Step 5's verdict row surfaces the real state.

---

## Step 4: Refresh `## GBrain Search Guidance` block in AGENTS.md

Capability check:

```bash
[ -d "${GSTACK_ROOT:-/-}/bin" ]&&[ -d "$GSTACK_ROOT/lib" ]||{ _r=$(git rev-parse --show-toplevel 2>/dev/null)/.agents/skills/gstack;[ -d "$_r/bin" ]||_r=${CODEX_HOME:-~/.codex}/skills/gstack;[ -d "$_r/bin" ]||{ echo "gstack: no install found (tried $_r). Fix: ./setup --host codex from your gstack checkout; ./setup --status shows it.">&2;exit 1;};GSTACK_ROOT=$_r;}
bun run $GSTACK_ROOT/bin/gstack-gbrain-read-capability.ts <user-args>
```

`<user-args>` are the same checked flags this /sync-gbrain invocation passed to
Step 2, unchanged (empty for a plain run). The helper needs no other input: run it once
and use its JSON result; do not inspect its source or the gbrain CLI first.

The helper reports JSON `status: ready` only after the successful code sync's
source and real worktree match `.gbrain-source`, the source registration points
to that worktree, and a bounded, source-scoped list/get returns the same page.
It never creates or deletes a page. A `get` may update gbrain's internal
retrieval metadata; the guarantee is no page or source mutation, not zero
internal writes. `status: unknown` (including transient CLI errors, stale state,
or an unverified response) is NOT evidence that the brain is unusable. A
`status: skipped` result for `--no-code`, `--dry-run`, `--refresh-cache`, or
`--audit` means no code-read probe was attempted. Do not run a write probe,
switch to another source, or claim a successful read.

Then update AGENTS.md based on the helper's status:

**If `status=ready`** — write or update the block. Idempotent: find the
HTML-comment-delimited block; replace its body if it exists; append at the
end of AGENTS.md if it doesn't. NEVER duplicate. Block is machine-AGNOSTIC
(no engine, no page counts, no last-sync time — those are in the existing
`## GBrain Configuration` block).

Verbatim block content (copy exactly):

```markdown
## GBrain Search Guidance (configured by /sync-gbrain)
<!-- gstack-gbrain-search-guidance:start -->

This worktree's pinned code source answered a source-scoped page read. This
does not verify semantic search or write availability. Prefer gbrain over Grep
when the question is semantic or when you don't know the exact identifier yet;
if a query fails, report that failure rather than assuming the index is healthy.

**This worktree is pinned to a worktree-scoped code source** via the
`.gbrain-source` file in the repo root (kubectl-style context).
`gbrain code-def`, `code-refs`, `code-callers`, `code-callees`, `search`, and
`query` from anywhere under this worktree route to that source by default —
no `--source` flag needed (gbrain >= 0.41.38.0; on older gbrain the call-graph
commands need `--source "$(cat .gbrain-source)"`). Conductor sibling worktrees
of the same repo each have their own pin and their own indexed pages, so
semantic results match the code on disk here.

Call-graph queries (`code-callers`/`code-callees`) also need the graph to be
built first. A `count: 0` has several causes, and only one is fixed by
`/sync-gbrain --dream` (or `--full`): the graph was never built. Check the others
first: the source may hold no code at all (`gbrain code-def <any-symbol>
--source <id>` answers `status: out_of_scope`), the symbol may be dotted (these
verbs take a bare name), or `--all-sources` was used. `--dream` also needs a
schema pack that extracts code symbols; on another pack it completes, the graph
stays empty and it reports a WARN. `code-def`/`code-refs` need the same
extraction.

Two indexed corpora available via the `gbrain` CLI:
- This worktree's code (auto-pinned via `.gbrain-source`).
- `~/.gstack/` curated memory (registered as `gstack-brain-<user>` source via
  the existing federation pipeline).

Prefer gbrain when:
- "Where is X handled?" / semantic intent, no exact string yet:
    `gbrain search "<terms>"` or `gbrain query "<question>"`
- "Where is symbol Y defined?" / symbol-based code questions:
    `gbrain code-def <symbol>` or `gbrain code-refs <symbol>`
- "What calls Y?" / "What does Y depend on?":
    `gbrain code-callers <symbol>` / `gbrain code-callees <symbol>`
- "What did we decide last time?" / past plans, retros, learnings:
    `gbrain search "<terms>" --source gstack-brain-<user>`

Grep is still right for known exact strings, regex, multiline patterns, and
file globs. Run `/sync-gbrain` after meaningful code changes; for ongoing
auto-sync across all worktrees, run `gbrain autopilot --install` once per
machine — gbrain's daemon handles incremental refresh on a schedule.

Safety: don't run `/sync-gbrain` while `gbrain autopilot` is active — the
orchestrator refuses destructive source ops when it detects a running autopilot
to avoid racing it. Prefer registering user repos with `gbrain sources
add --path <dir>` (no `--url`): URL-managed sources can auto-reclone, and the
sync code walk for them requires an explicit `--allow-reclone` opt-in.

<!-- gstack-gbrain-search-guidance:end -->
```

Read AGENTS.md once and compute its new content. The replacement target is
the entire region from `<!-- gstack-gbrain-search-guidance:start -->` through
`<!-- gstack-gbrain-search-guidance:end -->`. If those markers are missing,
search for `## GBrain Search Guidance (configured by /sync-gbrain)` heading
and replace from there to the next `## ` or EOF. If no heading exists, append
the entire block at the end of AGENTS.md.

**Atomic write (the only write path; do not Edit AGENTS.md in place):** Write
the complete new content to `AGENTS.md.sync-gbrain.tmp` beside it, then `mv` it
over AGENTS.md, so a crash mid-write never leaves the file half-modified. Verify
the block count in the same Bash call as the `mv`, then go to Step 5.

**If `status=unknown`** — preserve the existing guidance block, if any, and
report the helper's reason as WARN with advice to retry `/sync-gbrain` or the
read check when the transient failure clears. Do not install new guidance on
an unknown result or remove the existing guidance merely because this read
could not verify it. The `## GBrain Configuration` block stays in place.

**If `status=skipped`** — leave guidance unchanged. Report that code readiness
was not probed in this mode, not that it passed or failed.

Do NOT crash if AGENTS.md is missing or unwritable — log a warning and
continue.

---

## Step 5: Verdict block (idempotent doctor output)

Print a status block matching `/setup-gbrain` Step 10 conventions. Each row
is `[OK]/[FIX]/[WARN]/[ERR]`. Reuse `gbrain doctor --json --fast` for
informational rows but DO NOT gate the guidance block on doctor (doctor
fails for reasons unrelated to code search).

```
gbrain status: GREEN

  CLI ............. OK   <gbrain version>
  Engine .......... OK   <pglite|supabase>
  Capability ...... OK   source-scoped page read verified (no page/source mutation)
  CWD source ...... OK   <gstack-code-{repo_slug}> (page_count=<N>)
  Call graph ...... OK   <N> edges resolved (code-callers/callees live)
  ~/.gstack source. OK   <gstack-brain-{user}> (page_count=<N>) — managed by /setup-gbrain
  Memory sync ..... OK   <artifacts_sync_mode>
  Transcripts ..... OK   <recent|all> | INFO <off|not set>: skipped
  AGENTS.md ....... OK   ## GBrain Search Guidance present
  Last sync ....... OK   <last_sync from state file>

Run `/sync-gbrain` again any time gbrain feels off; safe and idempotent.
```

The **Call graph** row reports the most authoritative signal available:

1. **If a dream stage ran this invocation** (`--dream`, or `--full` auto-build),
   mirror its row verbatim — it's the ground truth for this run:
   - `OK   <N> edges resolved (code-callers/callees live)`
   - `WARN dream ran but this source's schema pack does not extract code symbols
     — switch to a code-aware pack (\`gbrain schema use <pack>\`)`
   - `WARN dream ran but the embed phase failed (missing embedding key)`
   - `WARN dream ran but resolved 0 edges (no code symbols matched yet)`
2. **Otherwise** fall back to the `CYCLE` value from Step 3.5, with honest wording
   (a completed cycle proves a cycle ran, NOT that edges exist):
   - `completed` → `OK   cycle complete — code-callers/callees live IF this source's pack extracts code symbols`
   - `never` → `WARN call graph not built — run /sync-gbrain --dream`
   - `unknown` → `WARN could not probe call graph (doctor unavailable) — run /sync-gbrain --dream if code-callers returns 0`

Any `WARN` Call graph row flips the verdict to YELLOW.

If any row is YELLOW or RED, the verdict line says so and the failing rows
surface a one-line next action. An unknown read gives `Capability ...... WARN
source-scoped read unverified; guidance preserved — retry /sync-gbrain` and
flips the verdict to YELLOW, not RED.
For a skipped probe, show `Capability ...... WARN  code read not probed in
this mode; guidance unchanged` and do not print a GREEN capability verdict.
A `never`/`unknown` Call graph row flips the verdict to YELLOW.

---

## Concurrency note

This skill is safe to run concurrently from multiple terminals on the same
machine. The orchestrator acquires a lock at `~/.gstack/.sync-gbrain.lock` before
any state-file or AGENTS.md mutation and exits with code 2 if another sync is
in flight. Stale locks (process died) auto-clear after 5 minutes.

## Cross-machine note

The `## GBrain Search Guidance` block is committed to the repo's AGENTS.md
and travels with `git push`/`git pull` — NOT through `~/.gstack/.brain-allowlist`
(which is for `~/.gstack/` brain-sync only). On a different machine with a synced
AGENTS.md but no local gbrain, /sync-gbrain reports an unknown read and
preserves the block rather than deleting committed instructions based on a
transient or machine-local failure. Agents must not treat unknown as ready.

## Status reporting

End with a Completion Status (per the preamble protocol):
- **DONE** — all stages green, AGENTS.md guidance block present, verdict GREEN.
- **DONE_WITH_CONCERNS** — sync ran but at least one stage failed or capability
  read was unverified. List which and preserve retry guidance.
- **BLOCKED** — could not acquire lock, gbrain not on PATH, or per-repo policy
  is deny. State the blocker.
- **NEEDS_CONTEXT** — /setup-gbrain has not been run, or `gbrain doctor` shows
  a state that requires user decision (e.g., engine migration).
