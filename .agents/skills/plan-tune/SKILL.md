---
name: plan-tune
description: |
  Self-tuning question sensitivity + developer psychographic for gstack (v1: observational).
  Review which AskUserQuestion prompts fire across gstack skills, set per-question preferences
  (never-ask / always-ask / ask-only-for-one-way), inspect the dual-track
  profile (what you declared vs what your behavior suggests), and enable/disable
  question tuning. Conversational interface — no CLI syntax required.
  
  Use when asked to "tune questions", "stop asking me that", "too many questions",
  "show my profile", "what questions have I been asked", "show my vibe",
  "developer profile", or "turn off question tuning". (gstack)
  
  Proactively suggest when the user says the same gstack question has come up before,
  or when they explicitly override a recommendation for the Nth time.
---

# plan-tune

Confirm the tuning request and opt-in before reading or modifying developer preferences.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · /plan-tune — Question Tuning + Developer Profile (v1 observational) · Step 0: Detect what the user wants
- [Parte 03](references/workflow/part-03.md) — Consent + opt-in · 5-Q setup (post-consent, or via Setup gate) · Inspect profile · Review question log · Set a preference · Edit declared profile · Show gap
- [Parte 04](references/workflow/part-04.md) — Stats · Recent auto-decisions · Audit unmarked questions · Dream cycle review · Dream cycle distill (manual trigger) · Important Rules
