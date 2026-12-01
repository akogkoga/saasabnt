---
name: pair-agent
description: |
  Pair a remote AI agent with your browser. One command generates a setup key and
  prints instructions the other agent can follow to connect. Works with OpenClaw,
  Hermes, Codex, Cursor, or any agent that can make HTTP requests. The remote agent
  gets its own tab with full page access by default (the pairing ceremony is the
  trust boundary; --restrict narrows it).
  Use when asked to "pair agent", "connect agent", "share browser", "remote browser",
  "let another agent use my browser", or "give browser access". (gstack)
  Voice triggers (speech-to-text aliases): "pair agent", "connect agent", "share my browser", "remote browser access".
---

# pair-agent

Check the user's authorization and browser scope before sharing any browser session.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · /pair-agent — Share Your Browser With Another AI Agent · How it works · SETUP (run this check BEFORE any browse command) · Step 1: Check prerequisites · Step 2: Ask what they want · Step 3: Local or remote?
- [Parte 03](references/workflow/part-03.md) — Step 4: Execute pairing · Step 5: Verify connection · What the remote agent can do · Troubleshooting · Platform-specific notes · Revoking access
