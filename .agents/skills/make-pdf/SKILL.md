---
name: make-pdf
description: |
  Turn any markdown file into a publication-quality PDF. Proper 1in margins,
  intelligent page breaks, page numbers, cover pages, running headers, curly
  quotes and em dashes, clickable TOC, diagonal DRAFT watermark. Not a draft
  artifact — a finished artifact. Use when asked to "make a PDF", "export to
  PDF", "turn this markdown into a PDF", or "generate a document". (gstack)
  Voice triggers (speech-to-text aliases): "make this a pdf", "make it a pdf", "export to pdf", "turn this into a pdf", "turn this markdown into a pdf", "generate a pdf", "make a pdf from", "pdf this markdown".
---

# make-pdf

Check the renderer, select a publication layout and verify the exported PDF.

Read the scope gate and setup sections that apply before running commands. Load the parts for the current phase in order and consult verification or output sections before reporting. Interpret existing file links and paths in the references relative to this skill directory. Check runtime dependencies in the current environment and use the permissions of the active session.

## Workflow references

- [Parte 01](references/workflow/part-01.md) — Introduction and prerequisites · Preamble (run first) · MAKE-PDF SETUP (run this check BEFORE any make-pdf command) · Plan Mode Safe Operations · Skill Invocation During Plan Mode · Artifacts Sync (skill start) · Model-Specific Behavioral Patch (gpt) · Voice · Completion Status Protocol · Operational Self-Improvement · Telemetry (run last) · Plan Status Footer · make-pdf: publication-quality PDFs from markdown
- [Parte 02](references/workflow/part-02.md) — Core patterns · Common flags · When to run it · Debugging · Output contract
