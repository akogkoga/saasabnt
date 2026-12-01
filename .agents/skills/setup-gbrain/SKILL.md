---
name: setup-gbrain
description: |
  Set up gbrain for this coding agent: install the CLI, initialize a
  local PGLite or Supabase brain, register MCP, capture per-remote trust
  policy. One command from zero to "gbrain is running, and this agent
  can call it." Use when: "setup gbrain", "connect gbrain", "start
  gbrain", "install gbrain", "configure gbrain for this machine". (gstack)
---

# setup-gbrain

Inspect the existing installation and consult only the applicable onboarding steps.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · /setup-gbrain — Coding-Agent Onboarding for gbrain · User-invocable · Step 1: Detect current state
- [Parte 03](references/workflow/part-03.md) — Step 1.5: Broken-local-engine remediation · Step 1.7: Code-intelligence provider choice (Step 0 of indexing) · Step 2: Pick a path (AskUserQuestion) · Step 3: Install gbrain CLI (if missing)
- [Parte 04](references/workflow/part-04.md) — Step 4: Initialize the brain · Step 5: Verify gbrain doctor · Step 5a: Register gbrain as Claude Code MCP · Step 6: Per-remote policy (gated repo-import)
- [Parte 05](references/workflow/part-05.md) — Step 7: Offer artifacts sync + wire it into gbrain · Step 7.5: Transcript ingest consent · Step 8: Persist ## GBrain Configuration in AGENTS.md · Step 9: Smoke test · Step 9.5: Brain trust policy
- [Parte 06](references/workflow/part-06.md) — Step 10: GREEN/YELLOW/RED verdict block (idempotent doctor output) · /setup-gbrain --cleanup-orphans · Telemetry · Important Rules
