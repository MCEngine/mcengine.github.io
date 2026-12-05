---
name: Legacy Shared Assets
description: The pre-Silver-Glass theme files under docs/styles and docs/scripts that external sites import by URL and that must stay in place.
tags:
  - agents/domain
  - area/legacy
related:
  - "[[site-layout]]"
  - "[[0005-legacy-assets-stay-in-place]]"
source-paths:
  - docs/styles/
  - docs/scripts/
updated: 2026-12-05
---

# Legacy Shared Assets

Three files predate the Silver Glass system and stay at stable URLs because sites that have not moved here import them directly: [[0005-legacy-assets-stay-in-place]].

## Structure

| Path | Imported as |
|------|-------------|
| `docs/styles/main/style.css` | `https://mcengine.github.io/styles/main/style.css` |
| `docs/styles/important/main.css` | `https://mcengine.github.io/styles/important/main.css` |
| `docs/scripts/main/script.js` | `https://mcengine.github.io/scripts/main/script.js` |

## Rules and Invariants

- Do not move, rename or break these files.
- Consumers are the `mcvalac.github.io`, `mcshot.github.io` and `mchaagenti.github.io` sites. When a legacy path changes, update every consumer in the same change set.
