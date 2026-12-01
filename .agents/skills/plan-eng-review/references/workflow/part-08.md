## Review Readiness Dashboard

After completing the review, read the review log and config to display the dashboard.

```bash
[ -d "${GSTACK_ROOT:-/-}/bin" ]&&[ -d "$GSTACK_ROOT/lib" ]||{ _r=$(git rev-parse --show-toplevel 2>/dev/null)/.agents/skills/gstack;[ -d "$_r/bin" ]||_r=${CODEX_HOME:-~/.codex}/skills/gstack;[ -d "$_r/bin" ]||{ echo "gstack: no install found (tried $_r). Fix: ./setup --host codex from your gstack checkout; ./setup --status shows it.">&2;exit 1;};GSTACK_ROOT=$_r;}
$GSTACK_ROOT/bin/gstack-review-read
```

**1. Choose the records to display.** Use the latest record for each row below.
Do not use a record older than 7 days to clear a row, and never substitute an older
success for a newer failure. Ship metrics are not review records.

| Row | Choose the latest of | Status suffix |
|---|---|---|
| Eng Review | `review` or `plan-eng-review` | (DIFF) or (PLAN) |
| CEO Review | `plan-ceo-review` | — |
| Design Review | `plan-design-review` or `design-review-lite` | (FULL) or (LITE) |
| Adversarial | `adversarial-review` or legacy `codex-review` | — |
| Outside Voice | `codex-plan-review` from CEO or Eng review | — |

Keep each record's host, source, outside_provider, outside_status and phase.
Historical source "claude" is a native subagent; "claude-code" is the external CLI.
Do not infer old providers or unknown models from today's harness. A native result
does not fill missing, disabled or skipped outside coverage.

**Source attribution:** Append a recorded `via` to the suffix, for example
"CLEAR (PLAN via /autoplan)" or "CLEAR (DIFF via /ship)". Without `via`, keep
"CLEAR (PLAN)" or "CLEAR (DIFF)". Below the dashboard, group `autoplan-voices`
and `design-outside-voices` by workflow run and phase. Show each phase's provider
and outside_status; retain partial coverage. These details do not clear Eng Review.

**2. Check freshness before choosing a verdict.**

- **Content-first rule:** For `review`, `adversarial-review`, `codex-review`,
  ship-stage reviews and `design-review-lite`, use `review_freshness.status`
  and show its `reason`. CURRENT means a completed clean review whose start and
  end content fingerprints equal the current `---WTREE---` fingerprint. This
  fingerprint covers working-tree content, not just the commit.
  STALE or UNVERIFIED cannot clear Eng Review. Missing `review_freshness`,
  including legacy log-only records, means UNVERIFIED. Never fall back to HEAD
  equality or commit distance for diff evidence, even at zero commits.
  Show recorded cycles, completed/converged fields and missing source/phase
  coverage. Unknown coverage is not a pass.
- **Plan records** (plan-ceo-review, plan-eng-review, plan-design-review and
  codex-plan-review) use the 7-day window, not the working-tree fingerprint.
  If `plan_sha256` is present, you may compare the plan file and report a mismatch.
  For plan records only, compare the recorded commit with `---HEAD---`.
  If different, run `git rev-list --count STORED_COMMIT..HEAD` and report
  "Note: {skill} review from {date} may be stale — {N} commits since review".
  A failed command means UNKNOWN, treated as stale. Without commit tracking,
  retain the note to consider re-running. Omit staleness notes when all reviews
  are current.

**3. Choose the historical verdict.** CLEARED requires the selected Eng Review
to be `clean`, within 7 days and fresh under step 2. Otherwise report NOT CLEARED
and its missing, stale or open-issue reason. If `skip_eng_review` is true, show
"SKIPPED (global)" for Eng Review and CLEARED for this dashboard.
Eng Review is required by default; `gstack-config set skip_eng_review true` disables that requirement.

Other rows provide context, not a substitute for Eng Review:
- Recommend CEO Review for product/business or scope decisions, not routine fixes or cleanup.
- Recommend Design Review for UI/UX work, not backend, infrastructure or prompt-only work.
- Adversarial review always includes a native pass. Available, enabled outside
  challenges supplement it; diffs of 200+ lines also get the structured P1 gate.
- Outside Voice is the default-on plan review after CEO/Eng review. `codex_reviews`
  disables that extra step. Provider failure uses native fallback and records
  missing outside coverage; this dashboard row never gates shipping.

**4. Display the dashboard.** Show missing, stale, disabled or unavailable results
explicitly, never as CLEAR. Display a fresh `clean` result as CLEAR and
`issues_open` as ISSUES OPEN without changing the stored status.

```
+====================================================================+
|                    REVIEW READINESS DASHBOARD                       |
+====================================================================+
| Review          | Runs | Last Run            | Status    | Required |
|-----------------|------|---------------------|-----------|----------|
| Eng Review      |  1   | 2026-03-16 15:00    | CLEAR     | YES      |
| CEO Review      |  0   | —                   | —         | no       |
| Design Review   |  0   | —                   | —         | no       |
| Adversarial     |  0   | —                   | —         | no       |
| Outside Voice   |  0   | —                   | —         | no       |
+--------------------------------------------------------------------+
| VERDICT: CLEARED — Eng Review passed                                |
+====================================================================+
```

## Next Steps — Review Chaining

In finish step 5, offer applicable routes from the published dashboard:
- **A) Run /plan-design-review:** unreviewed UI scope (frontend, CSS, views or
  interactions in the diagram/findings).
- **B) Run /plan-ceo-review:** optionally, an unreviewed significant product change
  (new user-facing features, changed direction or substantial scope expansion).
- **C) Ready to implement — run /ship when done**

Flag stale CEO/design reviews from contradictory assumptions or significant commit
drift. If no further review is needed or `skip_eng_review: true`, state
"All relevant reviews complete. Run /ship when ready."

AskUserQuestion with only the applicable options. This is **navigation only**:
copy the working plan's task prerequisites, dependencies and execution order
without adding or strengthening them in the question or descriptions. A test
required before editing one function does not make every independent lane wait.
A next-step answer approves no implementation change.

## Learning hooks

In finish step 6, keep the working plan/approvals fixed. Review operational learnings
per preamble; use Capture Learnings below for other discoveries. Never log twice.

## Capture Learnings

If you discovered a non-obvious pattern, pitfall, or architectural insight during
this session, log it for future sessions:

```bash
[ -d "${GSTACK_ROOT:-/-}/bin" ]&&[ -d "$GSTACK_ROOT/lib" ]||{ _r=$(git rev-parse --show-toplevel 2>/dev/null)/.agents/skills/gstack;[ -d "$_r/bin" ]||_r=${CODEX_HOME:-~/.codex}/skills/gstack;[ -d "$_r/bin" ]||{ echo "gstack: no install found (tried $_r). Fix: ./setup --host codex from your gstack checkout; ./setup --status shows it.">&2;exit 1;};GSTACK_ROOT=$_r;}
GSTACK_BIN=$GSTACK_ROOT/bin
$GSTACK_BIN/gstack-learnings-log '{"skill":"plan-eng-review","type":"TYPE","key":"SHORT_KEY","insight":"DESCRIPTION","confidence":N,"source":"SOURCE","files":["path/to/relevant/file"]}'
```

**Types:** `pattern` (reusable approach), `pitfall` (what NOT to do), `preference`
(user stated), `architecture` (structural decision), `tool` (library/framework insight),
`operational` (project environment/CLI/workflow knowledge).

**Sources:** `observed` (you found this in the code), `user-stated` (user told you),
`inferred` (AI deduction), `cross-model` (both Claude and Codex agree).

**Confidence:** 1-10. Be honest. An observed pattern you verified in the code is 8-9.
An inference you're not sure about is 4-5. A user preference they explicitly stated is 10.

**files:** Include the specific file paths this learning references. This enables
staleness detection: if those files are later deleted, the learning can be flagged.

**Only log genuine discoveries.** Don't log obvious things. Don't log things the user
already knows. A good test: would this insight save time in a future session? If yes, log it.



**Calibration gate status:** No supported preamble/config produces `BRAIN_CALIBRATION_WRITEBACK`. Skip unless that source explicitly enables it. Personal trust/MCP availability cannot enable it; never set it yourself.

## Brain Calibration Write-Back (gated)

`BRAIN_CALIBRATION_WRITEBACK` is a reserved default-off gate; this runtime does not set it. Skip this section and continue the finish sequence. Do not enable it or infer permission from brain availability. The contract below is retained for future gated integration, not an instruction to write now.

Skip unless `BRAIN_CALIBRATION_WRITEBACK` is set and the preamble/brain-health
output or gstack config shows `brain_trust_policy@<endpoint-hash>=personal`.
If unknown, skip. If both gates pass, record one durable
typed prediction with `mcp__gbrain__takes_add`; if unavailable, use
`mcp__gbrain__put_page` with a gstack:takes fence block.

Take frontmatter:
```yaml
kind: bet
holder: <user identity from whoami>
claim: <one-line prediction the skill is making>
weight: 0.7
since_date: <today's date>
expected_resolution: <date in 1-3 months depending on skill>
source_skill: plan-eng-review
```

After write, invalidate affected digests:

```bash
[ -d "${GSTACK_ROOT:-/-}/bin" ]&&[ -d "$GSTACK_ROOT/lib" ]||{ _r=$(git rev-parse --show-toplevel 2>/dev/null)/.agents/skills/gstack;[ -d "$_r/bin" ]||_r=${CODEX_HOME:-~/.codex}/skills/gstack;[ -d "$_r/bin" ]||{ echo "gstack: no install found (tried $_r). Fix: ./setup --host codex from your gstack checkout; ./setup --status shows it.">&2;exit 1;};GSTACK_ROOT=$_r;}
GSTACK_BIN=$GSTACK_ROOT/bin
SLUG=$($GSTACK_BIN/gstack-slug --get SLUG 2>/dev/null) || true
  # (no per-skill invalidation targets configured)
```

## Recovery routing

At every STOP or failed check, use this route; do not restart.

**Paused question:** Wait for its actual answer without completion telemetry or ExitPlanMode.
Handle a remedy answer under **Record the answer**; handle a selector answer at
its menu. A call with no result that the user may have seen is still pending; do not resend it.

**Repairable write/read failure:** Stop before the dependent question or output.
Use that step's stated recovery, then repeat its full Read-back verification.
If no recovery is specified or it fails, follow **Blocked outcome**. Never turn
a failed permitted save into a chat-only success.

**Late change or missing work:** Return to the affected review stage; new or
reopened choices use Decision procedure. Refresh affected tests, tasks,
dependencies and parallelization. Repeat Approval readiness, then Required
outputs steps 1–4 for changed outputs before choosing navigation again. Unchanged saved outputs
may reuse their successful Review Log. If a final gate discovers stale evidence,
follow **Blocked outcome** first; then resume here.

**Blocked outcome:** Stop the review and report `BLOCKED`, the missing path/work, actual attempts and what is needed to resume. Label complete chat-only output **not persisted**; it supplies no saved-review or completion credit. If startup values and a permitted telemetry command are available, run **Telemetry (run last)** once with `OUTCOME=error` and the actual `ERROR_MESSAGE`/`FAILED_STEP`. Do not call ExitPlanMode. Resume at the failed step using Recovery routing.

## Section self-check (before you finish)

Confirm you read the section and completed Scope Challenge, Sections 1–4,
Outside Voice and outputs. If evidence is missing, Read the `review-sections` section inlined in this SKILL.md
and use Recovery routing above. Preserve verified work.

## EXIT PLAN MODE GATE (BLOCKING)

Run this final verification for every review target, in every host mode. It
checks the completed work; only the later ExitPlanMode call is plan-mode-only.

Confirm Approval readiness passed for the current decisions. This is a
read-only verification, not a new approval or output-writing step. If it is
stale, report the stale verification and stop before success telemetry;
follow **Blocked outcome**. Resume under **Recovery routing → Late change or missing work**.

Verify all five checks against the selected report file:
1. Read the report file after your most recent write.
2. Its LAST `## ` heading is exactly `## GSTACK REVIEW REPORT`.
3. The report table has all six columns: Review / Trigger / Why / Runs / Status /
   Findings. It includes VERDICT and, when applicable, OUTSIDE COVERAGE / CROSS-MODEL.
4. Its final non-whitespace line is the exact unbolded `NO UNRESOLVED DECISIONS`,
   or the last bullet under `**UNRESOLVED DECISIONS:**`. A bolded sentinel,
   missing status or trailing prose fails this check.
5. Confirm `gstack-review-log` was called and `gstack-review-read` ran at
   least once for the completed saved review.

Apply **Review record and write policy**: forbidden report/log persistence or
an unrecovered save cannot pass. If any check fails, follow **Blocked outcome**
without success telemetry or ExitPlanMode. Body prose cannot replace the
separate terminal structured report.

After the gate passes: **Telemetry (run last)** once with `OUTCOME=success`, then cache refresh. Make no further working-plan or approval changes between verification and exit.

## Brain Cache Background Refresh

After the skill's work completes (and telemetry has logged), kick a
background refresh of any cache digest that's getting close to its TTL.
This is non-blocking — the user doesn't wait. Next invocation benefits
from the warm cache.

```bash
[ -d "${GSTACK_ROOT:-/-}/bin" ]&&[ -d "$GSTACK_ROOT/lib" ]||{ _r=$(git rev-parse --show-toplevel 2>/dev/null)/.agents/skills/gstack;[ -d "$_r/bin" ]||_r=${CODEX_HOME:-~/.codex}/skills/gstack;[ -d "$_r/bin" ]||{ echo "gstack: no install found (tried $_r). Fix: ./setup --host codex from your gstack checkout; ./setup --status shows it.">&2;exit 1;};GSTACK_ROOT=$_r;}
GSTACK_BIN=$GSTACK_ROOT/bin
SLUG=$($GSTACK_BIN/gstack-slug --get SLUG 2>/dev/null) || true
($GSTACK_BIN/gstack-brain-cache refresh --project "$SLUG" 2>/dev/null &) || true
```


After success telemetry and cache dispatch, call ExitPlanMode for the selected next step only when the host is in plan mode. Outside plan mode, finish the review in the current conversation; do not call ExitPlanMode.
