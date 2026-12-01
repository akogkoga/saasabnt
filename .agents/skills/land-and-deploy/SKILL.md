---
name: land-and-deploy
description: |
  Land and deploy workflow. Merges the PR, waits for CI and deploy,
  verifies production health via canary checks. Takes over after /ship
  creates the PR. Use when: "merge", "land", "deploy", "merge and verify",
  "land it", "ship it to production". (gstack)
---

# land-and-deploy

Identify the pull request, deployment target and allowed actions before merge or deployment operations.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Repo Ownership — See Something, Say Something · Search Before Building · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer
- [Parte 03](references/workflow/part-03.md) — Third-Party Web Actions · BROWSER SETUP (Aside — run this check BEFORE any browser step) · Browser fallback: gstack's own headless browser · Step 0: Detect platform and base branch · /land-and-deploy — Merge, Deploy, Verify · User-invocable · Arguments · Automation and approval · Voice & Tone
- [Parte 04](references/workflow/part-04.md) — Step 1: Pre-flight · Step 1.5: First-run dry-run validation · Step 1.5 (dry-run flow): First-run / config-changed validation · Step 2: Pre-merge checks · Step 3: Wait for CI (if pending)
- [Parte 05](references/workflow/part-05.md) — Step 3.4: VERSION drift detection (workspace-aware ship)
- [Parte 06](references/workflow/part-06.md) — Step 3.5: Pre-merge readiness gate
- [Parte 07](references/workflow/part-07.md) — Step 4: Merge the PR · Step 5: Deploy strategy detection
- [Parte 08](references/workflow/part-08.md) — Step 6: Wait for deploy (if applicable) · Step 7: Canary verification (conditional depth) · Step 8: Revert (if needed) · Step 9: Deploy report · Step 10: Suggest follow-ups · Section self-check (before you finish) · Important Rules
