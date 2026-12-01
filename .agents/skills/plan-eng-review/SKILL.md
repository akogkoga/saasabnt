---
name: plan-eng-review
description: |
  Eng manager-mode plan review. Lock in the execution plan — architecture,
  data flow, diagrams, edge cases, test coverage, performance. Walks through
  issues interactively with opinionated recommendations. Use when asked to
  "review the architecture", "engineering review", or "lock in the plan".
  Proactively suggest when the user has a plan or design doc and is about to
  start coding — to catch architecture issues before implementation. (gstack)
  Voice triggers (speech-to-text aliases): "tech review", "technical review", "plan engineering review".
---

# plan-eng-review

Resolve the scope gate before reviewing architecture, quality, tests or performance.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Plan Review Mode · Scope gate (FIRST — overrides everything below). This is a hard STOP. · Preamble (after scope gate) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format
- [Parte 02](references/workflow/part-02.md) — Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt) · Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Repo Ownership — See Something, Say Something · Search Before Building · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · Priority hierarchy · My engineering preferences (use these to guide your recommendations):
- [Parte 03](references/workflow/part-03.md) — Cognitive Patterns — How Great Eng Managers Think · Documentation and diagrams: · Brain Context (preflight) · Web research runs in Aside · Design context · Prerequisite Skill Offer · Engineering review · Review preparation · Review record and write policy · Prior Learnings · Retrospective learning
- [Parte 04](references/workflow/part-04.md) — Confidence Calibration · Decision procedure · Scope Challenge
- [Parte 05](references/workflow/part-05.md) — Review Sections (after scope is agreed)
- [Parte 06](references/workflow/part-06.md) — Outside Voice — Independent Plan Challenge (default-on)
- [Parte 07](references/workflow/part-07.md) — Final planning decisions · Approval readiness · Required outputs · Implementation Tasks · Plan File Review Report · Review Log
- [Parte 08](references/workflow/part-08.md) — Review Readiness Dashboard · Next Steps — Review Chaining · Learning hooks · Capture Learnings · Brain Calibration Write-Back (gated) · Recovery routing · Section self-check (before you finish) · EXIT PLAN MODE GATE (BLOCKING) · Brain Cache Background Refresh
