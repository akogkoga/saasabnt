---
name: sync-gbrain
description: |
  Keep gbrain current with this repo's code and refresh agent search
  guidance in AGENTS.md. Wraps the gstack-gbrain-sync orchestrator with
  state probing, native code-surface registration, capability checks,
  and a verdict block. Re-runnable, idempotent. Use when: "sync gbrain",
  "refresh gbrain", "re-index this repo", "gbrain search isn't finding
  things". (gstack)
---

# sync-gbrain

Probe the current installation and consult the applicable update and verification steps.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · /sync-gbrain — Keep gbrain current and teach the agent to use it · User-invocable
- [Parte 03](references/workflow/part-03.md) — Step 1: State probe · Step 1.5: Local engine pre-flight · Step 1.6: Transcript consent · Step 2: Run the orchestrator · Step 3: Code-index health check
- [Parte 04](references/workflow/part-04.md) — Step 3.5: Call-graph health check (offer --dream) · Step 4: Refresh ## GBrain Search Guidance block in AGENTS.md · Step 5: Verdict block (idempotent doctor output) · Concurrency note · Cross-machine note · Status reporting
