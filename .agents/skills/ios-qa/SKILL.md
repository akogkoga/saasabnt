---
name: ios-qa
description: |
  Live-device iOS QA for SwiftUI apps. Connects to a real iPhone via USB
  CoreDevice IPv6 tunnel, reads Swift source to understand every screen, then
  runs a vision-driven agent loop: screenshot → analyze → decide → act →
  verify → repeat. All interaction happens via HTTP to an embedded
  StateServer in the app under test. Optionally exposes the device over
  Tailscale so remote agents (OpenClaw, Codex, any HTTP-capable agent) can
  run iOS QA from anywhere without touching the hardware.
  Use when asked to "ios qa", "test my iPhone app", "find bugs on the device",
  or "qa the iOS app". (gstack)
  Voice triggers (speech-to-text aliases): "iOS quality check", "test the iPhone app", "run iOS QA".
---

# ios-qa

Verify a supported device or simulator and use the applicable test and evidence sections.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Repo Ownership — See Something, Say Something · Search Before Building · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · Live-device iOS QA · Architecture · Prerequisites · Phase 0: Session warm-start (optional)
- [Parte 03](references/workflow/part-03.md) — Phase 1: Read source, plan codegen · Phase 2: Bootstrap the device bridge · Phase 3: Vision-driven agent loop · Modes · Demo mode · Failure modes + recovery · Cleanup
