---
name: spec
description: |
  Turn vague intent into a precise, executable spec in five phases. Files the issue,
  optionally spawns a Claude Code agent in a fresh worktree, and lets /ship close
  the source issue on merge. Use when asked to "spec this out", "file an issue",
  "write up a ticket", "make this a GitHub issue", or "turn this into a backlog item".
  (gstack)
---

# spec

Identify the product and audience, then capture the decisions and acceptance criteria needed for implementation.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Repo Ownership — See Something, Say Something · Search Before Building · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer
- [Parte 03](references/workflow/part-03.md) — Third-Party Web Actions · /spec — Author a Backlog-Ready Spec (issue + optional agent spawn) · Flag Reference (parse from the user's initial invocation)
- [Parte 04](references/workflow/part-04.md) — Process (STRICT — do not skip or combine phases)
- [Parte 05](references/workflow/part-05.md) — How to Ask Questions · Issue Quality Standards · Issue Structure Templates · Rules · Anti-Patterns · Handoff · Section self-check (before you finish)
