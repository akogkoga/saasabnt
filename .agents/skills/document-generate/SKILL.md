---
name: document-generate
description: |
  Generate missing documentation from scratch for a feature, module, or entire project.
  Uses the Diataxis framework (tutorial / how-to / reference / explanation) to produce
  complete, structured documentation. Can be invoked standalone or called by
  /document-release when it finds coverage gaps. Use when asked to "write docs",
  "generate documentation", "document this feature", "create a tutorial", or
  "explain this module". (gstack)
---

# document-generate

Establish the reader, scope and Diátaxis document type before writing and verifying the result.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · AskUserQuestion Format · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt)
- [Parte 02](references/workflow/part-02.md) — Voice · Context Recovery · Writing Style (skip entirely if EXPLAIN_LEVEL: terse appears in the preamble echo OR the user's current message explicitly requests terse / no-explanations output) · Completeness Principle — Boil the Ocean · Confusion Protocol · Claimed Limitations Need Evidence · Context Health (soft directive) · Question Tuning (skip entirely if QUESTION_TUNING: false) · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · Step 0: Detect platform and base branch · Document Generate: Diataxis Documentation Writer · Step 0: Scope & Intent · Step 1: Codebase Archaeology (Research Phase)
- [Parte 03](references/workflow/part-03.md) — Step 2: Diataxis Partitioning · Step 3: Write Reference Documentation First · Step 4: Write Explanation Documentation · Step 5: Write How-To Guides · Verification · Troubleshooting · Step 2: (Build the first working piece) · Step N: (Final step) · What you built · Important Rules
