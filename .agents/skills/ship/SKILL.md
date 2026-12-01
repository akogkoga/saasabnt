---
name: ship
description: |
  Ship workflow: detect + merge base branch, run tests, review diff, bump VERSION,
  update CHANGELOG, commit, push, create PR. Use when asked to "ship", "deploy",
  "push to main", "create a PR", "merge and push", or "get it deployed".
  Proactively invoke this skill (do NOT push/PR directly) when the user says code
  is ready, asks about deploying, wants to push code up, or asks to create a PR. (gstack)
---

# ship

Review the base and change scope, run the applicable release checks and confirm authorized publication steps.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Repo Ownership — See Something, Say Something · Search Before Building · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer
- [Parte 03](references/workflow/part-03.md) — Third-Party Web Actions · Ship: Fully Automated Ship Workflow · Section index — Read each section when its situation applies · Step 0: Detect platform and base branch · Step 0.9: Apple target detection · Step 1: Pre-flight
- [Parte 04](references/workflow/part-04.md) — Review Readiness Dashboard · Step 2: Distribution Pipeline Check · Step 3: Merge the base branch (BEFORE tests) · Step 11.5: Bind the reviews · Step 12: Version bump (auto-decide) · Step 14: TODOS.md (auto-update)
- [Parte 05](references/workflow/part-05.md) — Step 14.5: Documentation audit (every ship) · Step 15: Commit (bisectable chunks) · Step 16: Verification Gate · Step 17: Push · Step 18: Prepare publication metadata · Step 20: Persist ship metrics · Step 21: Plan-tune discoverability nudge (first-successful-ship only) · Section self-check (before you finish) · Important Rules
