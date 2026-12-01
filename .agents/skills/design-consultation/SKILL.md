---
name: design-consultation
description: |
  Design consultation: understands your product, researches the landscape, proposes a
  complete design system (aesthetic, typography, color, layout, spacing, motion), and
  generates font+color preview pages. Creates DESIGN.md as your project's design source
  of truth. For existing sites, use /plan-design-review to infer the system instead.
  Use when asked to "design system", "brand guidelines", or "create DESIGN.md".
  Proactively suggest when starting a new project's UI with no existing
  design system or DESIGN.md. (gstack)
---

# design-consultation

Identify the audience, goals and existing design system before evaluating design decisions.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Repo Ownership — See Something, Say Something · Search Before Building · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · /design-consultation: Your Design System, Built Together
- [Parte 03](references/workflow/part-03.md) — Phase 0: Pre-checks · BROWSER SETUP (Aside — run this check BEFORE any browser step) · Browser fallback: gstack's own headless browser · DESIGN SETUP (run this check BEFORE any design mockup command) · Prior Learnings
- [Parte 04](references/workflow/part-04.md) — Phase 1: Product Context · Web research runs in Aside · Phase 2: Research (only if user said yes)
- [Parte 05](references/workflow/part-05.md) — Phase 3: The Complete Proposal
- [Parte 06](references/workflow/part-06.md) — Design Outside Voices (independent) · Phase 4: Drill-downs (only if user requests adjustments)
- [Parte 07](references/workflow/part-07.md) — Phase 5: Design System Preview (default ON) · Phase 6: Write DESIGN.md & Confirm
- [Parte 08](references/workflow/part-08.md) — Capture Learnings · Important Rules
