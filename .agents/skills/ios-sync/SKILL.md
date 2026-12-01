---
name: ios-sync
description: |
  Regenerate the iOS debug bridge against the latest upstream gstack
  templates. Updates StateServer.swift, DebugOverlay.swift, Package.swift,
  and the typed @Observable state accessors. Use after you upgrade gstack
  or add new ViewModels/properties that need accessor coverage.
  Use when asked to "resync the iOS debug bridge", "regenerate iOS
  accessors", or "update the gstack iOS instrumentation". (gstack)
  Voice triggers (speech-to-text aliases): "resync the iOS debug bridge", "regenerate iOS accessors", "update the gstack iOS instrumentation".
---

# ios-sync

Check which DebugBridge version the project uses and validate regenerated output.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · Resync the iOS debug bridge · Phase 1: Detect installed version · Phase 2: Regenerate codegen output · Phase 3: Review the generated diff · Phase 4: Verify · Failure modes
