---
name: skillify
description: |
  Codify the most recent successful /scrape flow into a permanent
  browser-skill on disk. Future /scrape calls with the same intent run
  the codified script in ~200ms instead of re-driving the page. Walks
  back through the conversation, synthesizes script.ts + script.test.ts
  + fixture, runs the test in a temp dir, and asks before committing.
  Use when asked to "skillify", "codify", "save this scrape", or
  "make this permanent". (gstack)
---

# skillify

Check the provenance and scope of the recorded workflow before writing or evaluating a skill.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · /skillify — codify the last scrape into a permanent skill · Iron contract — never write a half-broken skill to disk · Step 1 — Provenance guard (D1) · Step 2 — Propose name + triggers · Step 3 — Synthesize script.ts (D2)
- [Parte 03](references/workflow/part-03.md) — Step 4 — Capture the fixture · Step 5 — Write script.test.ts · Step 6 — Resolve the canonical SDK path + read it · Step 7 — Stage the skill (D3 atomic write) · Step 8 — Run $B skill test against the staged dir · Step 9 — Approval gate · Step 10 — Commit (atomic) or discard · Step 11 — Confirm + verify · Limits (be honest) · What this skill does NOT do · Capture Learnings
