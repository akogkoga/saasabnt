---
name: plan-devex-review
description: |
  Interactive developer experience plan review. Explores developer personas,
  benchmarks against competitors, designs magical moments, and traces friction
  points before scoring. Three modes: DX EXPANSION (competitive advantage),
  DX POLISH (bulletproof every touchpoint), DX TRIAGE (critical gaps only).
  Use when asked to "DX review", "developer experience audit", "devex review",
  or "API design review".
  Proactively suggest when the user has a plan for developer-facing products
  (APIs, CLIs, SDKs, libraries, platforms, docs). (gstack)
  Voice triggers (speech-to-text aliases): "dx review", "developer experience review", "devex review", "devex audit", "API design review", "onboarding review".
---

# plan-devex-review

Review the affected developer journey and document gaps in practical setup and use.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Repo Ownership — See Something, Say Something · Search Before Building · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · Step 0: Detect platform and base branch · /plan-devex-review: Developer Experience Plan Review · DX First Principles
- [Parte 03](references/workflow/part-03.md) — The Seven DX Characteristics · Cognitive Patterns — How Great DX Leaders Think · DX Scoring Rubric (0-10 calibration) · TTHW Benchmarks (Time to Hello World) · Hall of Fame Reference · Priority hierarchy · PRE-REVIEW SYSTEM AUDIT (before Step 0) · Brain Context (preflight) · Auto-Detect Product Type + Applicability Gate · Web research runs in Aside · Step 0: DX Investigation (before scoring)
- [Parte 04](references/workflow/part-04.md) — Prerequisite Skill Offer · Step 0 continued · The 0-10 Rating Method · Review Sections (8 passes, after Step 0 is complete)
- [Parte 05](references/workflow/part-05.md) — Prior Learnings
- [Parte 06](references/workflow/part-06.md) — Outside Voice — Independent Plan Challenge (default-on)
- [Parte 07](references/workflow/part-07.md) — How to ask questions · Required Outputs · Implementation Tasks · Plan File Review Report · GSTACK REVIEW REPORT · Review Log
- [Parte 08](references/workflow/part-08.md) — Review Readiness Dashboard · Capture Learnings · Brain Calibration Write-Back (gated) · Brain Cache Background Refresh · Next Steps — Review Chaining · Mode Quick Reference · Formatting Rules · Section self-check (before you finish) · EXIT PLAN MODE GATE (BLOCKING)
