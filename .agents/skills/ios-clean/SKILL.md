---
name: ios-clean
description: |
  Remove the DebugBridge SPM package and all #if DEBUG wiring from an iOS
  app. Cleans up StateServer, DebugOverlay, accessor codegen output, and
  app-side hooks installed by /ios-qa. This is a convenience wrapper —
  the structural Release-build guard (Package.swift conditional + CI
  swift build -c release check) is the safety-critical path.
  Use when asked to "clean the iOS debug bridge", "remove DebugBridge",
  or "strip the gstack iOS instrumentation". (gstack)
  Voice triggers (speech-to-text aliases): "clean the iOS debug bridge", "remove DebugBridge", "strip the gstack iOS instrumentation".
---

# ios-clean

Identify the installed DebugBridge artifacts and check the cleanup scope before modifying the app.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · Strip the DebugBridge from an iOS app · What it removes · What it does NOT touch · Phase 1: Inventory · Phase 2: Remove · Phase 3: Verify · Reversibility
