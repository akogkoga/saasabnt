## How to Ask Questions

- **3-5 questions per round, max.** Prioritize highest-ambiguity first.
- **Number every question.** Don't bury them in paragraphs.
- **End every message with your questions.** Last thing the user reads.
- **Call out assumptions explicitly.** "I'm assuming this only affects the admin
  role — is that right?"
- **Reference specific code when you can.** Don't ask "does this touch the
  database?" — look at the code and ask "this needs a new column on `orders` —
  or is a separate table better?"
- **Verify current state before proposing changes.** Check the code, cite what you
  found with file paths. Don't assume from memory.

For multiple-choice questions where the user is picking from a known set, use
`AskUserQuestion`. For open-ended interrogation, ask inline in the chat — the
user can answer naturally.

---

## Issue Quality Standards

### 1. Stakeholder Context ("Why This Matters")

Explain who cares and why — from the end user, product, and engineering
perspectives. The implementer should understand the *value* they're delivering,
not just the mechanics.

### 2. Verified Current State

Document what exists today before proposing changes. Cite specific files, line
numbers, and observed behavior. Include a verification date if the state could
drift.

### 3. Audit Tables for Landscape Context

When the change affects one member of a family (one worker, one endpoint, one
service), show the *full landscape* — what's already correct, what needs work,
how they compare. This prevents tunnel vision and reveals related problems.

```
| Component | Has X | Has Y | Gap     |
|-----------|-------|-------|---------|
| Widget A  | ✅    | ❌    | Needs Y |
| Widget B  | ❌    | ✅    | Needs X |
| Widget C  | ✅    | ✅    | None    |
```

### 4. Quantified Impact

Numbers, not adjectives. Percentages, counts, dollars, time savings, row counts,
before/after. "Several files" → "47 files across 12 directories." "Improves
performance" → "reduces query from ~500ms to ~50ms (10x)." If you lack numbers,
say so and explain how to get them.

### 5. Prioritized Recommendations with Rationale

Tier work (Critical / High / Medium / Low) with a one-sentence rationale per
tier. Explain the *sequencing rationale* — why this order, not just what the
order is.

### 6. "What's Working Well" / "Do Not Touch"

For audit or refactoring issues, explicitly state what is correct and must not
change. Prevents the implementer from "fixing" non-broken things into
regressions.

### 7. Dependency Graphs for Multi-Part Work

```
#1 Foundation ─┬─> #2 Core Feature A
               └─> #3 Core Feature B ──> #4 Advanced Feature

#5 Independent (can start anytime)
```

Include a rationale explaining *why* this order.

### 8. Schema, API Shapes, and Data Models

Actual SQL, actual interfaces, actual request/response shapes — not pseudocode,
not descriptions. Close enough that the implementer makes zero design decisions.

### 9. File Reference Table

Full paths from repo root. Line numbers when referencing specific logic.

```
| File                        | Change                         |
|-----------------------------|--------------------------------|
| `src/services/order.py`     | Add expiry check               |
| `src/services/order.py:42`  | Fix null handling in get_by_id |
| `tests/test_order.py`       | New tests for expiry           |
```

### 10. Testable Acceptance Criteria

Numbered. Pass/fail. No subjective language.

- ✅ "Orders older than 30 days return HTTP 410 for all 4 user roles"
- ✅ "Query time for 10K-row table under 100ms (EXPLAIN ANALYZE)"
- ❌ "The feature works correctly"
- ❌ "Edge cases are handled"

### 11. Testing Pyramid

Specify what to test at each layer:

```
| Layer       | What                               | Count |
|-------------|------------------------------------|-------|
| Unit        | `order_service.is_expired()`       | +3    |
| Integration | Create order → expire → verify 410 | +2    |
| E2E         | Login → view orders → see expired  | +1    |
```

### 12. Root Cause Analysis (bugs and quality issues)

Explain *why* the problem exists before proposing the fix. The implementer needs
the root cause to validate the solution and avoid introducing the same class of
bug elsewhere.

### 13. Effort Breakdown

Per-component, not just a total. "~12h" → "2h schema + 3h service + 4h tests +
3h frontend." Enables planning and task splitting.

### 14. Rollback Strategy

For anything touching data, infrastructure, or shared state: how do we undo
this? Even "revert the PR" is worth stating explicitly.

---

## Issue Structure Templates

### Standard Issues (default; bug, feature and refactor framings adapt within it)

```
## Context

[2-3 sentences: what exists today, why it's insufficient, why now. Frame from the
stakeholder perspective — who is affected and why they care.]

## Current State

[Verified description of current behavior. Audit table if this affects one member
of a family. File paths and line numbers. Verification date if state could drift.]

## Proposed Change

[What changes. Architecture diagram if helpful.]

### Implementation Details

[Specific files, schemas, API shapes, patterns to follow. Zero design decisions
left for the implementer.]

## Acceptance Criteria

1. [Specific, pass/fail, no subjective language]
2. [...]
3. Tests written and passing
4. No degradation of existing functionality

## Testing Plan

| Layer       | What                     | Count |
|-------------|--------------------------|-------|
| Unit        | [specific methods/logic] | +N    |
| Integration | [specific flows]         | +N    |
| E2E         | [specific user journeys] | +N    |

## Rollback Plan

[How to undo if something goes wrong]

## Effort Estimate

[Per-component breakdown]

## Files Reference

| File | Change |
|------|--------|
| `path/to/file:line` | What changes here |

## Out of Scope

- [Thing that seems related but is NOT part of this issue]

## Related

- #NNN — [related issue/PR]
```

### Epics

Add to the standard template:

```
## Child Issues

| # | Title | Priority | Effort | Status | Dependencies |
|---|-------|----------|--------|--------|--------------|

## Dependency Graph

[ASCII diagram]

## Sequencing Rationale

[Why this order — what breaks if reordered]

## Definition of Done

1. [Numbered, specific, measurable verification checkpoints]
```

### Audit / Cleanup Issues (routed via `--audit` flag)

Add to the standard template:

```
## Full Inventory

[Every instance — file paths, line numbers, code snippets. Exact count, not
"about N." Table format.]

## What's Working Well (Do Not Touch)

[Things that look like targets but must NOT be changed]

## Execution Plan

[Phases ordered by risk/dependency, with ordering rationale]
```

---

## Rules

1. **NEVER produce an issue after the first message.** Always start with Phase 1.
2. **Don't ask questions you can answer by reading code.** Read first, ask informed.
3. **Don't include code unless it removes ambiguity.** Schemas and API shapes yes.
   Random implementation snippets no.
4. **Don't leave design decisions for the implementer.** Decide them in conversation.
5. **Flag when something should be multiple issues.** Propose epic + children if scope
   has natural seams. Individual issues should be completable in 1-3 days.
6. **Match template to content.** Bug fixes don't need architecture diagrams. New
   subsystems don't need "Current vs Expected Behavior." Use what applies.
7. **Verify before asserting.** Read the file first. Cite what you found.
8. **Quantify or acknowledge you can't.** "Unknown — measure by [method]" beats vague.
9. **Explain sequencing.** Don't just list priorities — explain what makes Critical
   vs Medium, and why Phase 1 precedes Phase 2.

## Anti-Patterns

- Vague acceptance criteria ("works correctly", "handles edge cases")
- Vague file references ("somewhere in the auth module")
- Effort estimates without per-component breakdown
- Missing "Out of Scope" on anything beyond trivial scope
- Proposing changes without documenting verified current state
- Mixing process feedback with tactical fixes in one issue
- 20+ items in one issue without severity tiers and execution plan
- Generic Definition of Done ("feature works", "tests pass")
- Assuming existing code works as expected without verifying

---

## Handoff

- **Before `/spec`:** if the user is still exploring whether to build something,
  route them to `/office-hours` first. `/spec` is for work that has already
  passed the "is this worth building" bar.
- **After `/spec`:** if the spec describes architectural or design risk that
  needs review before implementation starts, suggest `/plan-eng-review` (or
  `/autoplan` for the full review gauntlet).
- **For implementation:** the issue itself is the handoff. The implementer can
  open it and execute without re-asking the user.
- **`/ship` integration:** when `/ship` opens a PR for a worktree that contains
  a `/spec` archive (frontmatter `spec_issue_number: <N>`) AND the PR delivers
  the full spec (acceptance criteria checked off per `/ship`'s existing
  plan-completion gate), `/ship` adds `Closes #<N>` to the PR body so merging
  auto-closes the source issue. Conditional — partial PRs do not auto-close, and
  the source issue is never inferred from the branch name.

---

## Section self-check (before you finish)

You ran a carved skill. If this run reached Phase 4.5 (the user confirmed the
Phase 4 draft), confirm you issued a Read for `sections/gate-and-file.md` before
running the gate, filing the issue, or writing the archive. If you executed any
part of Phase 4.5 or Phase 5 from memory without reading that section, you
skipped the source of truth — STOP, Read it now, and redo those steps (nothing
counts as filed until the section's own redaction and confirmation gates pass).
