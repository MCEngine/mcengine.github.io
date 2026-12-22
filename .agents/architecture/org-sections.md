---
name: Org Sections
description: Which organization sections exist under docs/ and which plugins, extensions and subpages each holds.
tags:
  - agents/domain
  - area/architecture
related:
  - "[[site-layout]]"
  - "[Add Plugin Pages](../skills/add-plugin-pages/SKILL.md)"
source-paths:
  - docs/mcengine/
  - docs/mcoriax/
  - docs/mcclauneck/
  - docs/mcpaimon/
  - docs/mcbelith/
  - docs/mcrealm/
  - docs/mcmultiverse/
updated: 2026-12-22
---

# Org Sections

## Structure

| Path | Holds |
|------|-------|
| `docs/mcengine/` | Org page, `github/` and `gitlab/` libraries with logs, `mclibs/` with modules and logs, and `gradle-plugin/` (`getting-started`, `conventions`, `configuration`, `publishing`, `migrating`, `logs`) |
| `docs/mcoriax/` | `mcidentity/` (`features`, `profession`, `commands`, `gui`, `storage`, `installation`, modules, logs and more) and `extension/mcidentity-{skill,rune,cosmetic,perks}/` |
| `docs/mcclauneck/` | `mceconomy/` and `extension/{mceconomy-market,mceconomy-slayer-rewards}/`, each with modules and logs |
| `docs/mcpaimon/` | `mcagents/` with modules and logs, and `extension/{mcagents-chat,mcagents-npc}/` |
| `docs/mcbelith/` | `mcpass/` with modules and logs |
| `docs/mcrealm/` | `mcrealm/` with `api/`, `common/`, `bukkit/`, `logs/` |
| `docs/mcmultiverse/` | `mcmultiverse/` with `api/`, `common/`, `bukkit/`, `logs/` |
| `docs/github/`, `docs/gitlab/` | Redirect stubs to `/mcengine/github/` and `/mcengine/gitlab/` |

## Rules and Invariants

- Each org also has styles in `docs/css/{org}/` and partials in `docs/partials/{org}/` where it needs them: [[site-layout]].
- Add a plugin or org with [Add Plugin Pages](../skills/add-plugin-pages/SKILL.md).
