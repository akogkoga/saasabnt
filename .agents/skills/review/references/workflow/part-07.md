## Step 5: Fix-First Review

Before edits, confirm every dispatched reader has returned or is confirmed stopped.
For an active or unknown reader/writer, wait or confirm it is stopped. If settlement
cannot be confirmed, persist incomplete at Step 5.8 and STOP without edits.
Terminal failure does not block fixes from independent evidence. Missing required
output still makes the pass incomplete, even after the reader is stopped.

Combine core, specialist, Step 4.7 QA, Step 4.8 adversarial and VALID & ACTIONABLE Greptile findings.
For QA findings, assign confidence (1–10) from replay/code evidence using Confidence
Calibration; retain Step 4.7's severity, not a severity inferred from confidence.
Run Step 5.0 severity/prior-skip dedup on all
findings before Step 5a classification. Then action every remaining finding.
Structured approval does not waive advisory/test_stub ASK gates.

### Step 5.0: Cross-review finding dedup

**Validate advisory severity first.** If a current finding has `"severity":"CRITICAL"` and `"advisory":true`, remove `advisory` and retain its `CRITICAL` severity. Handle it as a normal defect before suppression, classification, counting, scoring, and persistence. Never downgrade severity to make advisory metadata consistent. Valid INFORMATIONAL advisories remain advisory in every category, including simplification. A prior saved finding with contradictory CRITICAL/advisory metadata cannot establish a skipped defect or advisory decision: exclude it from reuse and revalidate the current finding.

Before classifying findings, check this branch's prior user skips.

```bash
[ -d "${GSTACK_ROOT:-/-}/bin" ]&&[ -d "$GSTACK_ROOT/lib" ]||{ _r=$(git rev-parse --show-toplevel 2>/dev/null)/.agents/skills/gstack;[ -d "$_r/bin" ]||_r=${CODEX_HOME:-~/.codex}/skills/gstack;[ -d "$_r/bin" ]||{ echo "gstack: no install found (tried $_r). Fix: ./setup --host codex from your gstack checkout; ./setup --status shows it.">&2;exit 1;};GSTACK_ROOT=$_r;}
$GSTACK_ROOT/bin/gstack-review-read
```

Parse only lines BEFORE `---CONFIG---` as JSONL; ignore the non-JSONL footer sections.

If no prior reviews exist or none have a `findings` array, skip history matching silently; still classify current findings.

**Shared-code advisory decisions use the stricter rule below.** Do not send a
finding through the ordinary primary-file rule if its category is `shared-libs`,
its fingerprint starts `shared-libs:`, or it has `evidence_paths` / `helper_target`.
Missing legacy metadata requires revalidation, not fallback to a line fingerprint.

For each JSONL entry that has a `findings` array, for ordinary findings only:
1. Collect all fingerprints where `action: "skipped"`
2. Note the `commit` field from that entry

If skipped fingerprints exist, get the list of files changed since that review:

```bash
git diff --name-only <prior-review-commit> HEAD
```

For every combined finding, including core, specialist, exploratory QA, adversarial and valid actionable Greptile findings, check:
- Does its fingerprint match a previously skipped finding?
- Is the finding's file path NOT in the changed-files set?
- Is it the same advisory/defect kind? Never use a skipped advisory to suppress a real defect, including a defect with a colliding supplied fingerprint.

Suppress only when all conditions hold: the user skipped the same unchanged finding.

Matching explicitly skipped shared-code advice requires the complete procedure below.
Failed/unknown eligibility requires fresh source review, never ordinary suppression.

**Reuse a skipped shared-code advisory only with complete structural evidence:**

1. **Read the evidence.** Read all supporting callers and the helper destination.
   Establish first-party authored provenance and whether the current extraction
   is worthwhile; the checker cannot decide that. Retain `evidence_paths`/`helper_target`.
2. **Run the checker.** From the repository root, pass the current finding as
   literal JSON on stdin. Replace REVIEW_START with this pass's captured token
   and the example paths/symbol with actual evidence. Keep the quoted delimiter.

```bash
[ -d "${GSTACK_ROOT:-/-}/bin" ]&&[ -d "$GSTACK_ROOT/lib" ]||{ _r=$(git rev-parse --show-toplevel 2>/dev/null)/.agents/skills/gstack;[ -d "$_r/bin" ]||_r=${CODEX_HOME:-~/.codex}/skills/gstack;[ -d "$_r/bin" ]||{ echo "gstack: no install found (tried $_r). Fix: ./setup --host codex from your gstack checkout; ./setup --status shows it.">&2;exit 1;};GSTACK_ROOT=$_r;}
GSTACK_BIN=$GSTACK_ROOT/bin
"$GSTACK_BIN/gstack-review-log" --check-shared-libs REVIEW_START <<'GSTACK_SHARED_LIBS_REUSE_JSON'
{"advisory":true,"severity":"INFORMATIONAL","evidence_paths":["src/caller-a.ts","src/caller-b.ts"],"helper_target":{"path":"src/shared.ts","symbol":"sharedHelper"}}
GSTACK_SHARED_LIBS_REUSE_JSON
```

3. **Act on its result.** Read the JSON. Only `reusable: true` permits suppression.
   False, command failure or unreadable output requires fresh source review and a
   new decision, never suppression. Do not supply your own snapshot, prior record or coverage.
4. **Persist through the logger.** The logger recomputes final coverage; never
   supply proof yourself. Real defects retain normal Fix-First handling independently.

**What a reusable result proves (do not reconstruct these checks yourself):**
- Identity: `sharedLibsFingerprint` plus the actual repo, raw branch and current snapshot.
  The checker reads REVIEW_START without consuming/replacing it. Sanitized branch names are not identity.
- Prior decision: completed/converged review, verified binding, explicit Skip and
  logger-versioned `snapshot_covered_paths`; older unversioned coverage needs a fresh decision.
- Source: `canReuseSharedLibsAdvisory` requires every supporting path's raw file
  byte-for-byte with its blob. Exclude assume-unchanged, skip-worktree and sparse index
  entries; symlinks/ancestors, submodules, ignored/outside or unreadable files;
  active/unknown Git filters, encodings and line conversion.
- Safe inspection: disables fsmonitor and optional locks; never uses external diff/textconv.
  Unknown evidence fails closed.

If N > 0, print once: "Suppressed N findings from prior reviews (previously skipped by user)"; do not repeat the items. Otherwise skip the summary.

**Only suppress `skipped` findings — never `fixed` or `auto-fixed`** (those might regress and should be re-checked).

Count only non-advisory defects in the final summary; list optional advice separately
with `[ADVISORY]`. Preserve advisory records and explicit decisions for
persistence, but exclude advisories from score penalties, unresolved-defect
totals, and clean-status blockers. This does not relax completion, convergence,
or missing-reviewer rules.

**Keep decisions through fix cycles:**
1. Immediately save completed AUTO-FIX/fix and explicit Skip actions in the Step 3
   action list, keeping defects separate from advice. For advice retain the helper's
   fingerprint, `advisory`, `evidence_paths` and `helper_target`.
2. Before reusing a decision, re-read every supporting caller and helper destination,
   including secondary callers and transformed/indirect paths. Compare their raw
   source with the decision evidence.
3. Unrelated auto-fixes do not reopen unchanged identity, contract and tradeoffs.
   Material proposal, behavior, migration or risk changes require a new question.
   Carrying this invocation's decisions cannot suppress new/recurring defects or
   replace Step 5.0's prior-review checker.

### Step 5a: Classify each finding

For each finding, classify as AUTO-FIX or ASK per the Fix-First Heuristic in
checklist.md. Critical findings lean toward ASK; informational findings lean
toward AUTO-FIX.

**Advisory override:** After severity validation, `advisory:true` is ASK-only. Never auto-apply an optional extraction, even when mechanical. Show `[ADVISORY]`, helper, caller migration, tests and estimated total savings for approval or Skip. Handle real defects independently.

**Test stub override:** Any finding that has a `test_stub` field, from a specialist or exploratory QA,
is reclassified as ASK regardless of its original classification. When presenting the ASK
item, show the proposed test file path and the test code. Step 5c's A) Fix writes the test and
repair in Step 5d's regression-before-repair order; B) Skip skips both; the defect stays unresolved. Derive the test file path from
the finding's `path` using project conventions (`spec/` for RSpec, `__tests__/` for
Jest/Vitest, `test_` prefix for pytest, `_test.go` suffix for Go). If the test file
already exists, append the new test.

### Step 5b: Auto-fix all AUTO-FIX items

Apply each fix directly. For each one, output a one-line summary:
`[AUTO-FIXED] [file:line] Problem → what you did`
Retain the completed action in the invocation action list before starting any re-review.

### Step 5c: Batch-ask about ASK items

Present remaining ASK items in ONE AskUserQuestion:

- Number each item with its severity label (or `[ADVISORY]` for optional advice), problem and recommended fix
- Options per item: A) Fix as recommended, B) Skip (describe only as: no code/index change; Skip recorded)
- Include an overall RECOMMENDATION

With 3 or fewer ASK items, individual AskUserQuestion calls are fine.
Retain each explicit Skip choice and its finding metadata in the invocation action list. Do not record an unanswered question as skipped or ask again about a decision already revalidated in this invocation.

### Step 5d: Apply user-approved fixes

Apply fixes where the user chose "Fix," including Step 1.5's approved TODO changes.
Output what was fixed.
For an approved defect regression, write the test and prove it fails for the original
defect before changing product code. Then require the regression, original probe and
adjacent happy path to pass. If that proof cannot run, report the coverage gap and do
not claim a verified repair. Healthy uncovered contracts need no invented failing bug.
After applying the approved fix, retain its `fixed` action and the original finding metadata in the invocation action list, even if the changed blocks or helper callers are subsequently removed. Approval alone is not a completed fix.
After verifying an approved regression and repair, output:
`[FIXED + TEST] [file:line] Problem -> fix + test at [test_path]`

If no ASK items exist (everything was AUTO-FIX), skip the question entirely.

### Verification of claims

Before final output, cite the line proving a safety claim, read and cite any
handling code you rely on, and name the test file and method for coverage claims.
Verify claims or flag them as unknown; "this looks fine" is not evidence.

### Greptile comment resolution

After outputting your own findings, if Greptile comments were classified in Step 2.5:

**Include a Greptile summary in your output header:** `+ N Greptile comments (X valid, Y fixed, Z FP)`

Before replying to any comment, run the **Escalation Detection** algorithm from greptile-triage.md to determine whether to use Tier 1 (friendly) or Tier 2 (firm) reply templates.

1. **VALID & ACTIONABLE comments:** Use their Step 5a–5d disposition; do not ask a second fix question. Step 5c alone supplies A) Fix / B) Skip for ASK items. After a completed fix, use the **Fix reply template** with diff and explanation; cite the current diff if uncommitted, never invent a commit SHA. A Skip leaves the defect unresolved and grants no new fix permission. If evidence disproves the finding, reclassify it below.

2. **FALSE POSITIVE comments:** These are reply decisions, not code approval. Show file:line (or [top-level]), summary, permalink and evidence, then ask:
   - A) Reply explaining why this is incorrect (recommended if clearly wrong)
   - B) Propose a code change
   - C) Ignore — don't reply, don't fix

   For A, use the **False Positive reply template** with evidence + suggested re-rank; save to both histories. For B, return to Steps 5c–5d with an ASK proposal. Show the exact change and any `test_stub`; wait for approval before editing. Retain the comment decision so re-entry does not repeat its question.

3. **VALID BUT ALREADY FIXED comments:** Reply using the **Already Fixed reply template** from greptile-triage.md — no AskUserQuestion needed:
   - Include what was done and the fixing commit SHA
   - Save to both per-project and global greptile-history

4. **SUPPRESSED comments:** Skip silently — these are known false positives from previous triage.

---

## Step 5.8: Persist Eng Review result

### 1. Re-review after edits

1. A pass covers Steps 3–5, including all reviewers before fixes. Allow at most 3 fix cycles:
   - Edited: increment CYCLES once. Below 3, repeat Steps 3–5 with a new
     REVIEW_START. At 3, persist `converged:false` and remaining findings by filling
     and saving the record below. Report nonconvergence and coverage gaps, then STOP
     this invocation, without a clean summary or a fourth pass.
   - No edits: fill the record below.
2. On a repeat, execute Steps 3–5 in order. At Step 4.7, reuse only this invocation's
   unchanged-input QA evidence; rerun affected probes after source, test, contract,
   command or fixture changes. Reusing a probe never skips a review step.
   A probe is affected when its entrypoint, dependencies, contract or replay inputs
   change. If impact is uncertain, rerun it.
3. **Verify completed actions.** On the final zero-edit pass, reconcile this
   invocation's actions with current findings. Deduplicate by structural identity
   and advisory/defect kind. For a completed extraction, retain `fixed` and the
   original `evidence_paths`/`helper_target`; use `sharedLibsFingerprint` on that
   metadata. Verify the replacement helper, remaining callers and tests without
   requiring deleted pre-extraction blocks. Current findings determine recurring
   defects and unresolved counts; earlier fixes do not suppress them.
4. **Recheck skipped advice.** Re-read its final-snapshot supporting source and
   reconfirm the decision; otherwise report its history without a reusable skip.
   The logger computes `snapshot_covered_paths` from eligible paths whose raw bytes
   equal the bound snapshot blobs (`[]` if none). Never carry prior-cycle, supplied
   or prior-record coverage forward or build this proof yourself. Fixed advice
   needs no skip coverage.

### 2. Fill the record

- `COMPLETED`: true only when the checklist, dispatched specialists and native
  Step 4.8 adversarial pass finish, and every required Step 4.7 probe passes.
  Any failed, blocked, inconclusive or not-run required probe means false, as does
  a failed native review. `/ship` named-risk acceptance cannot complete `/review`.
- `CONVERGED`: true only for a completed zero-edit pass; `CYCLES` counts editing
  passes, not findings or reviewer attempts.
- `STATUS`: `clean` only when completed with zero unresolved non-advisory
  defects; otherwise `issues_found`. An incomplete review with no defects has
  zero counts and `completed:false`; explain the gap. Advice never blocks clean
  status or relaxes completion, convergence, start-token or missing-reviewer rules.

The required in-host adversarial result controls native completion. Optional outside
attempts keep their own incomplete records when unavailable and cannot substitute
for the native result, or vice versa. Step 4.8's structured-review gate still applies.
An outside review reporting `unverified` or `unavailable` is missing coverage, never a
pass: report it with its reason.

- Use Step 4.6's `specialists` object unchanged, including its empty small-diff map.
  If this host omits Review Army, use `specialists: {}` without claiming specialist coverage.
- Build `findings` from Step 5's combined final-pass findings (core, specialist,
  adversarial, actionable Greptile, verified exploratory QA findings) and invocation actions. Retain `fingerprint`, `severity`
  (`CRITICAL|INFORMATIONAL`), `action`, and any `advisory`, `evidence_paths`,
  `helper_target`. Recheck source after fixes. The logger uses `sharedLibsFingerprint`,
  never supplied/model hashes.
  Actions: `auto-fixed` (Step 5b), `fixed` (approved **and completed** in Step 5d),
  `skipped` (explicit Skip in Step 5c). Advice is never `auto-fixed`; pending
  advice stays in the response, not the record. Exclude prior Step 5.0
  suppressions; include this invocation's revalidated decisions.

```bash
[ -d "${GSTACK_ROOT:-/-}/bin" ]&&[ -d "$GSTACK_ROOT/lib" ]||{ _r=$(git rev-parse --show-toplevel 2>/dev/null)/.agents/skills/gstack;[ -d "$_r/bin" ]||_r=${CODEX_HOME:-~/.codex}/skills/gstack;[ -d "$_r/bin" ]||{ echo "gstack: no install found (tried $_r). Fix: ./setup --host codex from your gstack checkout; ./setup --status shows it.">&2;exit 1;};GSTACK_ROOT=$_r;}
$GSTACK_ROOT/bin/gstack-review-log '{"skill":"review","timestamp":"TIMESTAMP","status":"STATUS","issues_found":N,"critical":N,"informational":N,"quality_score":SCORE,"specialists":SPECIALISTS_JSON,"findings":FINDINGS_JSON,"commit":"COMMIT","completed":COMPLETED,"converged":CONVERGED,"cycles":CYCLES}' --finish REVIEW_START
```

Use ISO 8601 `TIMESTAMP` and `git rev-parse --short HEAD` for `COMMIT`.
`quality_score` is Step 4.6's specialist score (`10.0` when small-diff specialists
were skipped or this host omits Review Army). This default is not completion evidence;
unresolved non-advisory core defects still count in `issues_found`,
`critical`, `informational`. The logger builds trusted `review_binding` from the
validated captured branch digest, discarding caller bindings. Never invent a binding
or replace REVIEW_START at log time; finish only the final core token.

### Report the final review

Emit one final report, merging all reviewers rather than concatenating their reports:
1. `Pre-Landing Review: N issues (X critical, Y informational)` counts final unresolved
   non-advisory defects. State INCOMPLETE if `COMPLETED` is false, even when N=0.
2. Use the checklist's action groups with confidence-tagged finding lines. Keep fixed,
   skipped and advisory items separate from unresolved defects; retain their dispositions.
3. Append Step 4.7's single `## Exploratory QA and Verification Results` section with
   current evidence and coverage gaps. Neither coverage gaps nor advice are defects.

