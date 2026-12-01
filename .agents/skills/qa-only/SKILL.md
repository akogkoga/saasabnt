---
name: qa-only
description: |
  Report browser/API/CLI/job/worker/webhook bugs. Produces a
  structured report with contract evidence or browser scores and repro steps — but never
  fixes anything. Use when asked to "just report bugs", "qa report only", or
  "test but don't fix". For the full test-fix-verify loop, use /qa instead.
  Proactively suggest when the user wants a bug report without any code changes. (gstack)
  Voice triggers (speech-to-text aliases): "bug report", "just check for bugs".
---

# qa-only

Scope the test surface and report observable quality findings with evidence.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Repo Ownership — See Something, Say Something · Search Before Building · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · /qa-only: Report-Only QA Testing · Section index — Read each section when its situation applies · Request Parameters · Test Plan Context · Prior Learnings
- [Parte 03](references/workflow/part-03.md) — Select Surfaces and Isolation · Prepare Report Artifacts · Browser Setup (conditional) · Run the Selected Checks · Output · Additional Rules (qa-only specific)
