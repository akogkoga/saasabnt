---
name: browse
description: |
  Drive a real browser through Aside: open a page, read it, click through a flow, take
  screenshots, check console errors. Use when asked to open a site, test a page, take a
  screenshot, or dogfood a flow. (gstack)
  Voice triggers (speech-to-text aliases): "open the browser", "look at this page".
---

# browse

Choose the browser mode for the requested interaction, then use its setup and command reference.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt) · Voice · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · browse: give the agent eyes · BROWSER SETUP (Aside — run this check BEFORE any browser step)
- [Parte 02](references/workflow/part-02.md) — Browser fallback: gstack's own headless browser · What this skill is for · Pick the mode · Run it · Report · What this skill does not do · Fallback command reference
- [Parte 03](references/workflow/part-03.md) — Snapshot Flags · Full Command List
