---
name: plan-design-review
description: |
  Designer's eye plan review — interactive, like CEO and Eng review.
  Rates each design dimension 0-10, explains what would make it a 10,
  then fixes the plan to get there. Works in plan mode. For live site
  visual audits, use /design-review. Use when asked to "review the design plan"
  or "design critique".
  Proactively suggest when the user has a plan with UI/UX components that
  should be reviewed before implementation. (gstack)
---

# plan-design-review

Resolve the scope gate before running the design audit or editing the plan.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · /plan-design-review: Designer's Eye Plan Review · Scope gate (FIRST — overrides everything below). This is a hard STOP. · Preamble (after scope gate) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start)
- [Parte 02](references/workflow/part-02.md) — Model-Specific Behavioral Patch (gpt) · Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Repo Ownership — See Something, Say Something · Search Before Building · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · Step 0: Detect platform and base branch
- [Parte 03](references/workflow/part-03.md) — Design Philosophy · Design Principles · Cognitive Patterns — How Great Designers See · UX Principles: How Users Actually Behave · Priority hierarchy · PRE-REVIEW SYSTEM AUDIT (before Step 0) · DESIGN SETUP (run this check BEFORE any design mockup command) · Brain Context (preflight) · Step 0: Design Scope Assessment
- [Parte 04](references/workflow/part-04.md) — Step 0.5: Visual Mockups (DEFAULT when DESIGN_READY)
- [Parte 05](references/workflow/part-05.md) — Design Outside Voices (independent) · The 0-10 Rating Method
- [Parte 06](references/workflow/part-06.md) — Review Sections (7 passes, after scope is agreed)
- [Parte 07](references/workflow/part-07.md) — Prior Learnings
- [Parte 08](references/workflow/part-08.md) — How to ask questions · Required Outputs · Implementation Tasks · Plan File Review Report · GSTACK REVIEW REPORT · Review Log
- [Parte 09](references/workflow/part-09.md) — Review Readiness Dashboard · Capture Learnings · Brain Calibration Write-Back (gated) · Brain Cache Background Refresh · Next Steps — Review Chaining · Formatting Rules · Section self-check (before you finish) · EXIT PLAN MODE GATE (BLOCKING)
