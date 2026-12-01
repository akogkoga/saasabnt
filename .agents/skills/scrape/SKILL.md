---
name: scrape
description: |
  Pull data from a web page through the Aside browser — your real, already
  signed-in sessions. Read-only; returns one JSON document. Use when asked to
  "scrape", "get data from", "pull", "extract from", or "what's on" a page. (gstack)
---

# scrape

Confirm the permitted read scope and use the read-only browser workflow.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt) · Voice · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · BROWSER SETUP (Aside — run this check BEFORE any browser step)
- [Parte 02](references/workflow/part-02.md) — Browser fallback: gstack's own headless browser · /scrape — pull data from a page · Step 1 — Determine intent · Step 2 — Refuse mutating intents · Step 3 — Read the page · When the read fails · What this skill does NOT do · Output discipline · Capture Learnings
