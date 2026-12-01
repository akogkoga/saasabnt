---
name: landing-report
description: |
  Read-only queue dashboard for workspace-aware ship. Shows which VERSION slots
  are currently claimed by open PRs, which sibling Conductor workspaces have
  WIP work likely to ship soon, and what slot /ship would pick next. No
  mutations — just a snapshot. Use when asked to "landing report", "what's in
  the queue", "show me open PRs", or "which version do I claim next". (gstack)
---

# landing-report

Identify the base branch and report the queue, checks and release state using current evidence.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · /landing-report — Version Queue Dashboard · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · Why this skill exists · Step 1: Detect platform and base branch · Step 2: Read current state · Step 3: Query the queue · Step 4: Render the dashboard · Step 5: Suggest next action · Plan Mode
