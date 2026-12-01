---
name: test-audit
description: |
  Find low-value or duplicate tests and the test-only code they keep alive.
  Report-only unless you approve a batch. Use for /test-audit. (gstack)
---

# test-audit

Scope the test suite, sample coverage and record gaps before proposing test changes.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · /test-audit: Test value sweep · Boundaries
- [Parte 03](references/workflow/part-03.md) — Step 1: Scope and seeds · Step 2: Mechanical pre-filter · Step 3: Evidence · Step 4: Report and sidecar · Step 5: One question per batch · Step 6: Apply an approved batch · Handoff
