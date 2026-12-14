---
name: 2026-12-05 Update Agent Docs
description: Rebuilt AGENTS.md and .agents/ to follow the agent docs rules.
tags:
  - agents/history
  - area/agent-docs
date: 2026-12-05
related:
  - "[Maintain Agent Docs](../../../skills/maintain-agent-docs/SKILL.md)"
---

# 2026-12-05 Update Agent Docs

## Summary

Replaced the universal pointer `AGENTS.md`, the root `INDEX.md` and the generic `.agents/` files with site-specific docs, state, decisions and history. Docs only, no site change.

## Changes

- Created: `architecture/page-template.md`, `architecture/org-sections.md`, `content/site-conventions.md`, `legacy/legacy-shared-assets.md`, `scripts/profession-generator.md`, five skills, `state/*`, `decisions/*`, `history/*`, `.gitignore` (ignores `.agents/plans/`).
- Updated: `AGENTS.md`.
- Moved: `architecture/website.md` to `architecture/site-layout.md` (split); `rules/repository.md` to `content/public-contract-only.md` (split).
- Removed: `INDEX.md`, `.agents/INDEX.md`, `.agents/README.md`, `.agents/git/*`, `.agents/rules/{iron,execution,README}.md`, `.agents/architecture/{README,agent-directories,index-template}.md`.

## Verification

- Local preview: not run (no site change).

## Agent Docs Updated

- [[project-status]]: Last Change link
