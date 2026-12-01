---
name: review
description: |
  Pre-landing PR review. Analyzes diff against the base branch for SQL safety, LLM trust
  boundary violations, conditional side effects, and other structural issues. Use when
  asked to "review this PR", "code review", "pre-landing review", or "check my diff".
  Proactively suggest when the user is about to merge or land code changes. (gstack)
---

# review

Review the identified change, trace impact and report actionable findings with source evidence.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Repo Ownership — See Something, Say Something · Search Before Building · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · Step 0: Detect platform and base branch · Pre-Landing PR Review · Step 1: Check branch
- [Parte 03](references/workflow/part-03.md) — Step 1.5: Scope Drift Detection · Step 2: Read the checklist · Step 2.5: Check for Greptile review comments
- [Parte 04](references/workflow/part-04.md) — Step 3: Get the diff · Step 3.4: Workspace-aware queue status (advisory) · Step 3.5: Slop scan (advisory) · Step 3.6: Gather review context · Prior Learnings · Web research runs in Aside · Step 4: Critical pass (core review)
- [Parte 05](references/workflow/part-05.md) — Confidence Calibration
- [Parte 06](references/workflow/part-06.md) — Step 4.8: Adversarial review (always-on)
- [Parte 07](references/workflow/part-07.md) — Step 5: Fix-First Review · Step 5.8: Persist Eng Review result
- [Parte 08](references/workflow/part-08.md) — Capture Learnings · Important Rules
