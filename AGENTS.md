---
name: Agent Entry File
description: Entry point for AI agents working in the mcengine.github.io repository. Summarizes the repository and links to detailed docs, skills, current state, and history.
tags:
  - agents/entry
updated: 2026-12-26
---

# Agent Entry File

> [!info] Audience
> This file and everything under `.agents/` are written for AI agents working in this repository. Human-facing documentation lives in `wiki/`, and `DESIGN.md` is the design system reference.

`mcengine.github.io` is the one static documentation website for every MCEngine family org, served by GitHub Pages from `docs/`. Each org has a section under `/{org}/`, with every plugin at `/{org}/{plugin}/` and its skills at `/{org}/{plugin}/skills/`. The old per-org sites only redirect here.

## Tech Stack

- Plain HTML, CSS and one JavaScript loader (`docs/js/site.js`); no build step, no package manager, no external assets
- Silver Glass design system in `DESIGN.md` and `docs/css/shared/`
- Python 3 scripts in `scripts/mcoriax/` generate the profession pages, and `scripts/skills/` and `scripts/license/` copy the skills and licenses of the plugins

## Repository Map

| Path | Purpose |
|------|---------|
| `docs/` | The served site: hub, `important/`, `license/`, org sections |
| `docs/css/`, `docs/js/`, `docs/partials/` | Theme, loader and shared header and footer |
| `docs/styles/`, `docs/scripts/` | Legacy assets imported by external sites |
| `scripts/mcoriax/`, `scripts/skills/`, `scripts/license/` | Generators of the profession, skill and license pages |
| `scripts/check_links.py` | Link checker |
| `wiki/` | Human docs: requirements, API, environment, system |
| `DESIGN.md` | Design system source of truth |

## Key Boundaries

- Pages show a module's public contract only, never its source: [Public Contract Only](.agents/content/public-contract-only.md).
- The site loads nothing from outside the repository: [Site Conventions](.agents/content/site-conventions.md).
- Header and footer come from partials at runtime: [Page Template](.agents/architecture/page-template.md).
- Legacy theme files must stay at their URLs: [Legacy Shared Assets](.agents/legacy/legacy-shared-assets.md).

## External Integrations

- The sites `mcvalac.github.io`, `mcshot.github.io` and `mchaagenti.github.io` import the legacy theme by URL: [Legacy Shared Assets](.agents/legacy/legacy-shared-assets.md).

## Documentation

- [Site Layout](.agents/architecture/site-layout.md): URL layout and file layout
- [Page Template](.agents/architecture/page-template.md): page head, partials, stylesheets
- [Org Sections](.agents/architecture/org-sections.md): orgs and plugins documented
- [Public Contract Only](.agents/content/public-contract-only.md): what pages may show
- [Site Conventions](.agents/content/site-conventions.md): self-containment and structure rules
- [Legacy Shared Assets](.agents/legacy/legacy-shared-assets.md): files that must not move
- [Profession Generator](.agents/scripts/profession-generator.md): scripts for the profession pages

## Skills

- [Add Plugin Pages](.agents/skills/add-plugin-pages/SKILL.md): document a plugin, extension or org
- [Add a Change Log Entry](.agents/skills/add-changelog-entry/SKILL.md): new version log
- [Copy the Skills](.agents/skills/copy-the-skills/SKILL.md): write the skill pages from the repositories
- [Copy the Licenses](.agents/skills/copy-the-licenses/SKILL.md): write the license pages from the repositories
- [Preview the Site](.agents/skills/preview-the-site/SKILL.md): serve and check pages
- [Regenerate Profession Pages](.agents/skills/regenerate-profession-pages/SKILL.md): run the generator
- [Maintain Agent Docs](.agents/skills/maintain-agent-docs/SKILL.md): keep these docs current

## State and History

- [Project Status](.agents/state/project-status.md): current state of the repository
- [Open Work](.agents/state/open-work.md): in-progress and planned work
- [Known Issues](.agents/state/known-issues.md): known bugs and limitations
- [History Index](.agents/history/history-index.md): chronological record of changes
- [Decisions Index](.agents/decisions/decisions-index.md): significant technical decisions

## Working Rules

- Before starting a task, read Project Status and Open Work.
- When a documented plugin changes, update its pages in the same piece of work: [Add a Change Log Entry](.agents/skills/add-changelog-entry/SKILL.md).
- After changing the repository, update the affected `.agents/` files and add a history entry, as described in [Maintain Agent Docs](.agents/skills/maintain-agent-docs/SKILL.md).
