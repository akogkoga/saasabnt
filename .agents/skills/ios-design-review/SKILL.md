---
name: ios-design-review
description: |
  Visual design audit for iOS apps on real hardware. Connects to a real
  iPhone via the same StateServer as /ios-qa, screenshots every screen,
  evaluates against Apple HIG, DESIGN.md, and design best practices. Scores
  each dimension 0-10 with "what would make it a 10" framing — mirrors
  /plan-design-review for browser. For plan-stage design review (before
  implementation), use /plan-design-review. For live web visual audits, use
  /design-review.
  Use when asked to "review the iOS design", "audit the iPhone app's
  visuals", or "design QA the iOS app". (gstack)
  Voice triggers (speech-to-text aliases): "review the iOS design", "audit the iPhone app's visuals", "design QA the iPhone app".
---

# ios-design-review

Check whether a supported iOS session is available before comparing screenshots and interaction behavior.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · iOS Design Review · Connection · Dimensions + scoring · Loop · Output · Failure modes
