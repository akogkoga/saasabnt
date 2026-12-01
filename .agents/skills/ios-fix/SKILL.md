---
name: ios-fix
description: |
  Autonomous iOS bug fixer. Takes a bug found by /ios-qa, reads the source,
  writes the fix, rebuilds, redeploys, and verifies the fix on the real
  device. Closes the loop: find bug → fix bug → confirm fix — zero human
  intervention. Captures the pre-bug state snapshot as a regression test
  fixture, so the bug can never recur silently.
  Use when /ios-qa reports a bug and you want it fixed automatically, or
  when asked to "fix this iOS bug", "patch the iPhone app", or "auto-fix
  the iOS issue". (gstack)
  Voice triggers (speech-to-text aliases): "fix the iOS bug", "patch the iPhone app", "auto-fix the iOS issue".
---

# ios-fix

Reproduce the reported app defect and confirm the applicable runtime before changing code.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · Autonomous iOS bug fixer · Iron Law · Phase 1: Reproduce the bug · Phase 2: Locate root cause · Phase 3: Apply fix · Phase 4: Verify · Phase 5: Add regression test · Failure modes
