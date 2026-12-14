---
name: Site Conventions
description: The self-containment and structure conventions every page, stylesheet and script of the documentation site must follow.
tags:
  - agents/domain
  - area/content
related:
  - "[[page-template]]"
  - "[[0003-self-contained-site]]"
source-paths:
  - docs/css/
  - docs/js/site.js
  - docs/partials/
updated: 2026-12-05
---

# Site Conventions

## Rules and Invariants

- Keep the site self-contained: no external fonts, scripts, stylesheets, CDNs, trackers or network calls at runtime. Inline small SVGs or data URIs when an asset is needed: [[0003-self-contained-site]]. ^self-contained-rule
- Never create a `.nojekyll` file. GitHub Pages serves the static files without one.
- CSS lives under `docs/css/`: the one theme in `docs/css/shared/`, styles any org may use in `docs/css/{folder}/`, styles one org uses in `docs/css/{org}/{folder}/`.
- Every page injects the shared header and footer through `docs/js/site.js` and `docs/partials/`: [[page-template]].
- Use the design tokens and components of `DESIGN.md`; do not invent colors or one-off styles.
- Keep files focused: one page is one folder.
- When a plugin is updated, update its pages here in the same piece of work: [Add a Change Log Entry](../skills/add-changelog-entry/SKILL.md).
