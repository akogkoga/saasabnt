---
name: design-review
description: |
  Designer's eye QA: finds visual inconsistency, spacing issues, hierarchy problems,
  AI slop patterns, and slow interactions — then fixes them. Iteratively fixes issues
  in source code, committing each fix atomically and re-verifying with before/after
  screenshots. For plan-mode design review (before implementation), use /plan-design-review.
  Use when asked to "audit the design", "visual QA", "check if it looks good", or "design polish".
  Proactively suggest when the user mentions visual inconsistencies or
  wants to polish the look of a live site. (gstack)
---

# design-review

Identify the product surface, review visual evidence and verify the requested fixes.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Repo Ownership — See Something, Say Something · Search Before Building · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · /design-review: Design Audit → Fix → Verify · Setup
- [Parte 03](references/workflow/part-03.md) — BROWSER SETUP (Aside — run this check BEFORE any browser step) · Browser fallback: gstack's own headless browser
- [Parte 04](references/workflow/part-04.md) — Test Framework Bootstrap
- [Parte 05](references/workflow/part-05.md) — DESIGN SETUP (run this check BEFORE any design mockup command) · Prior Learnings · UX Principles: How Users Actually Behave · Phases 1-6: Design Audit Baseline · Modes
- [Parte 06](references/workflow/part-06.md) — Phase 1: First Impression · Phase 2: Design System Extraction
- [Parte 07](references/workflow/part-07.md) — Phase 3: Page-by-Page Visual Audit
- [Parte 08](references/workflow/part-08.md) — Phase 4: Interaction Flow Review · Phase 5: Cross-Page Consistency · Phase 6: Compile Report · Design Critique Format · Important Rules · Output Structure
- [Parte 09](references/workflow/part-09.md) — Design Outside Voices (independent) · Phase 7: Triage · Phase 8: Fix Loop · Phase 9: Final Design Audit
- [Parte 10](references/workflow/part-10.md) — Phase 10: Report · Phase 11: TODOS.md Update · Capture Learnings · Additional Rules (design-review specific)
