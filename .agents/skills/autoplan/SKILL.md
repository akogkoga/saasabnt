---
name: autoplan
description: |
  Auto-review pipeline — reads the full CEO, design, eng, and DX review skills from disk
  and runs them sequentially with auto-decisions using 6 decision principles. Surfaces
  taste decisions (close approaches, borderline scope, outside-review disagreements) at a final
  approval gate. One command, fully reviewed plan out.
  Use when asked to "auto review", "autoplan", "run all reviews", "review this plan
  automatically", or "make the decisions for me".
  Proactively suggest when the user has a plan file and wants to run the full review
  gauntlet without answering 15-30 intermediate questions. (gstack)
  Voice triggers (speech-to-text aliases): "auto plan", "automatic review".
---

# autoplan

Select the plan under review, then use the planning stages appropriate to the requested scope.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Repo Ownership — See Something, Say Something · Search Before Building · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · Step 0: Detect platform and base branch · Design Doc Check
- [Parte 03](references/workflow/part-03.md) — Prerequisite Skill Offer · /autoplan — Auto-Review Pipeline · The 6 Decision Principles · Decision Classification · Sequential Execution — MANDATORY · What "Auto-Decide" Means · Filesystem Boundary — Claude Code Prompts · Phase 0: Intake + Restore Point · Phase 0.5: Outside reviewer preflight
- [Parte 04](references/workflow/part-04.md) — Phase 1: CEO Review (Strategy & Scope)
- [Parte 05](references/workflow/part-05.md) — Phase 2: Design Review (conditional — skip if no UI scope)
- [Parte 06](references/workflow/part-06.md) — Phase 2.5: DX Review (conditional — skip if no developer-facing scope)
- [Parte 07](references/workflow/part-07.md) — Phase 3: Eng Review + Dual Voices (always runs, always LAST — the required gate reviews the final amended plan) · Decision Audit Trail · Pre-Gate Verification · Phase 4: Final Approval Gate
- [Parte 08](references/workflow/part-08.md) — Implementation Tasks aggregator · Completion: Write Review Logs
