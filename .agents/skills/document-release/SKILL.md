---
name: document-release
description: |
  Release documentation audit. Reads relevant project docs, cross-references the
  diff, builds a Diataxis coverage map (reference/how-to/tutorial/explanation),
  updates README/ARCHITECTURE/CONTRIBUTING/AGENTS.md to match what shipped,
  detects architecture diagram drift, polishes CHANGELOG voice with a sell-test
  rubric, cleans up TODOS, and optionally bumps VERSION. Surfaces documentation
  debt in the PR body. Use when asked to "update the docs", "sync documentation",
  or "post-ship docs". Proactively suggest a documentation audit before merge. (gstack)
---

# document-release

Audit documentation against the release diff and update the references the release affects.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · Step 0: Detect platform and base branch · Document Release: Documentation Audit and Update · Ship-owned documentation mode · Documentation scope and discovery · Ship-owned documentation mode
- [Parte 03](references/workflow/part-03.md) — Discovery (both modes) · Step 1: Pre-flight & Diff Analysis · Step 1.5: Coverage Map (Blast-Radius Analysis) · Step 2: Per-File Documentation Audit · Step 3: Apply Auto-Updates · Step 4: Ask About Risky/Questionable Changes · Step 5: CHANGELOG Voice Polish · Step 6: Cross-Doc Consistency & Discoverability Check · Step 7: TODOS.md Cleanup · Step 8: VERSION Bump Question
- [Parte 04](references/workflow/part-04.md) — Claude Code Documentation Review (default-on)
- [Parte 05](references/workflow/part-05.md) — Step 9: Commit & Output · Important Rules
