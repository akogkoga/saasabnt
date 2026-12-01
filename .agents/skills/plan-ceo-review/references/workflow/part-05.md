## Continue after Step 0 (all modes)

> **STOP.** Before running the 11-section deep review, required outputs, and review report (only after Step 0 scope and mode are agreed), Read `sections/review-sections.md` relative to the installed `gstack-plan-ceo-review` SKILL.md directory and execute it
> in full. Do not work from memory — that section is the source of truth for this step.

## Section self-check (before you finish)

Confirm you Read `sections/review-sections.md` and executed Sections 1–10,
Section 11's findings or no-UI skip, required outputs and report from that file.
If the Summary or report preceded that Read, stop, Read and redo the review.

## EXIT PLAN MODE GATE (BLOCKING)

Read-only verification: apply **Artifact outcomes**. Missing plan/report saves
and failed permitted 0H metrics block completion. Best-effort history does not;
show unsaved fields and errors.

Verify `Approval readiness: PASS` against current row IDs and answer references.
If stale because a choice changed, stop and return to 0D for that choice only;
then repeat readiness, affected outputs, report Read-back, Review Log and
dashboard before returning here.

Verify all five checks:
1. Read the plan file after your most recent write.
2. Its LAST `## ` heading is exactly `## GSTACK REVIEW REPORT`.
3. The report contains the Runs / Status / Findings table and VERDICT, with
   OUTSIDE COVERAGE / CROSS-MODEL when applicable.
4. Its final non-whitespace line is the exact unbolded `NO UNRESOLVED DECISIONS`,
   or the last bullet under `**UNRESOLVED DECISIONS:**`. A bolded sentinel,
   missing status or any trailing prose fails this check.
5. For permitted history, confirm `gstack-review-log` was attempted and
   `gstack-review-read` ran. For forbidden history, confirm no write was attempted.
   Show unsaved fields and any errors as not persisted. Never invent dashboard
   results when its read fails.

Failed checks use **Gate outcome: Blocked**. Chat or body prose cannot replace
the verified terminal report. Do not call ExitPlanMode until all checks pass.

**Gate outcome:**
- **Pass with log-only gaps:** A verified report plus forbidden metadata or
  failed best-effort history can pass. Mark unsaved fields **not persisted**.
  Failed required writes still block.
- **Blocked:** Return the failed check and complete plan, report and summary.
  Label only unwritten artifacts **not persisted**; missing logs do not unsave
  a verified report. State **completion blocked**; end without success telemetry,
  ExitPlanMode or the queued handoff. Resume when the blocker is resolved.
- **Passed with a verified persisted report:** finish the cache refresh below,
  then run telemetry as the last review operation.

## Brain Cache Background Refresh

After the exit gate passes, start this nonblocking refresh before telemetry.
Then return to the finalization instructions below; the user need not wait for
the refresh process.

```bash
[ -d "${GSTACK_ROOT:-/-}/bin" ]&&[ -d "$GSTACK_ROOT/lib" ]||{ _r=$(git rev-parse --show-toplevel 2>/dev/null)/.agents/skills/gstack;[ -d "$_r/bin" ]||_r=${CODEX_HOME:-~/.codex}/skills/gstack;[ -d "$_r/bin" ]||{ echo "gstack: no install found (tried $_r). Fix: ./setup --host codex from your gstack checkout; ./setup --status shows it.">&2;exit 1;};GSTACK_ROOT=$_r;}
GSTACK_BIN=$GSTACK_ROOT/bin
SLUG=$($GSTACK_BIN/gstack-slug --get SLUG 2>/dev/null) || true
($GSTACK_BIN/gstack-brain-cache refresh --project "$SLUG" 2>/dev/null &) || true
```


After the refresh, run the preamble's **Telemetry (run last)** once. The review
is now finished. Call ExitPlanMode where required or return to the caller;
the chosen next-skill handoff starts a separate workflow.
