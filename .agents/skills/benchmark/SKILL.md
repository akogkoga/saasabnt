---
name: benchmark
description: |
  Performance regression detection. Establishes
  baselines for page load times, Core Web Vitals, and resource sizes.
  Compares before/after on every PR. Tracks performance trends over time.
  Use when: "performance", "benchmark", "page speed", "lighthouse", "web vitals",
  "bundle size", "load time". (gstack)
  Voice triggers (speech-to-text aliases): "speed test", "check performance".
---

# benchmark

Establish a comparable baseline, run performance measurements and report the observed regressions.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt) · Voice · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · BROWSER SETUP (Aside — run this check BEFORE any browser step)
- [Parte 02](references/workflow/part-02.md) — Browser fallback: gstack's own headless browser · /benchmark — Performance Regression Detection · User-invocable · Arguments · Instructions · Important Rules
