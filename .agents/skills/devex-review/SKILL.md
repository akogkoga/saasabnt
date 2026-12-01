---
name: devex-review
description: |
  Live developer experience audit. Actually TESTS the developer experience
  in the Aside browser: navigates docs, tries the getting started flow, times
  TTHW, screenshots error messages, evaluates CLI help text. Produces a DX
  scorecard with evidence. Compares against /plan-devex-review scores if they
  exist (the boomerang: plan said 3 minutes, reality says 8). Use when asked to
  "test the DX", "DX audit", "developer experience test", or "try the
  onboarding". Proactively suggest after shipping a developer-facing feature. (gstack)
  Voice triggers (speech-to-text aliases): "dx audit", "test the developer experience", "try the onboarding", "developer experience test".
---

# devex-review

Review a developer workflow from setup to delivery using observable friction and reproducible evidence.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Repo Ownership — See Something, Say Something · Search Before Building · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · Step 0: Detect platform and base branch
- [Parte 03](references/workflow/part-03.md) — BROWSER SETUP (Aside — run this check BEFORE any browser step) · Browser fallback: gstack's own headless browser · /devex-review: Live Developer Experience Audit
- [Parte 04](references/workflow/part-04.md) — DX First Principles · The Seven DX Characteristics · Cognitive Patterns — How Great DX Leaders Think · DX Scoring Rubric (0-10 calibration) · TTHW Benchmarks (Time to Hello World) · Hall of Fame Reference · Scope Declaration · Step 0: Target Discovery · Step 1: Getting Started Audit · Step 2: API/CLI/SDK Ergonomics Audit · Step 3: Error Message Audit · Step 4: Documentation Audit · Step 5: Upgrade Path Audit · Step 6: Developer Environment Audit · Step 7: Community & Ecosystem Audit · Step 8: DX Measurement Audit · DX Scorecard with Evidence · Boomerang Comparison · Review Log · Review Readiness Dashboard
- [Parte 05](references/workflow/part-05.md) — Plan File Review Report · GSTACK REVIEW REPORT · Capture Learnings · Next Steps · Formatting Rules
