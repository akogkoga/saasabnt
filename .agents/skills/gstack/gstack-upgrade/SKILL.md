---
name: gstack-upgrade
description: |
  Upgrade gstack to the latest version. Detects global vs vendored install,
  runs the upgrade, and shows what's new. Use when asked to "upgrade gstack",
  "update gstack", or "get latest version".
  Voice triggers (speech-to-text aliases): "upgrade the tools", "update the tools", "gee stack upgrade", "g stack upgrade".
---

# gstack-upgrade

Distinguish vendored and installed copies and verify the applicable upgrade path before changing either.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · /gstack-upgrade
- [Parte 02](references/workflow/part-02.md) — Inline upgrade flow
- [Parte 03](references/workflow/part-03.md) — Standalone usage
