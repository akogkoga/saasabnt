---
name: claude-code
description: |
  Claude Code CLI second opinion for non-Claude Code hosts. Review a diff,
  challenge a change for failure modes, or consult Claude with read-only repo
  access and session continuity. Use for "claude review", "claude challenge",
  "ask claude", or an explicit Claude Code second opinion. (gstack)
---

# claude-code

Confirm the requested Claude Code integration and check runtime availability before choosing the workflow.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Repo Ownership — See Something, Say Something · Search Before Building · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · Step 0: Detect platform and base branch · /claude-code — Claude Code second opinion
- [Parte 03](references/workflow/part-03.md) — Shared execution boundary · Review mode · Challenge mode · Consult mode · Errors and cleanup
