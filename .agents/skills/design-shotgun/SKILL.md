---
name: design-shotgun
description: |
  Design shotgun: generate multiple AI design variants, open a comparison board,
  collect structured feedback, and iterate. Standalone design exploration you can
  run anytime. Use when: "explore designs", "show me options", "design variants",
  "visual brainstorm", or "I don't like how this looks".
  Proactively suggest when the user describes a UI feature but hasn't seen
  what it could look like. (gstack)
---

# design-shotgun

Explore distinct visual directions for a defined brief and compare them before implementation.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · /design-shotgun: Visual Design Exploration · DESIGN SETUP (run this check BEFORE any design mockup command)
- [Parte 03](references/workflow/part-03.md) — UX Principles: How Users Actually Behave · Step 0: Session Detection · Step 1: Context Gathering · Step 2: Taste Memory
- [Parte 04](references/workflow/part-04.md) — Step 3: Generate Variants · Step 4: Comparison Board + Feedback Loop · Step 5: Feedback Confirmation · Step 6: Save & Next Steps · Important Rules
