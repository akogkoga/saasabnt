---
name: canary
description: |
  Post-deploy canary monitoring. Watches the live app for console errors,
  performance regressions, and page failures. Takes
  periodic screenshots, compares against pre-deploy baselines, and alerts
  on anomalies. Use when: "monitor deploy", "canary", "post-deploy check",
  "watch production", "verify deploy". (gstack)
---

# canary

Identify the deployment and authorization, then compare the canary's health with its baseline.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · BROWSER SETUP (Aside — run this check BEFORE any browser step)
- [Parte 03](references/workflow/part-03.md) — Browser fallback: gstack's own headless browser · Step 0: Detect platform and base branch · /canary — Post-Deploy Visual Monitor · User-invocable · Arguments · Instructions · Important Rules
