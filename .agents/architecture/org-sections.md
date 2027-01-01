---
name: Org Sections
description: Which organization sections exist under docs/ and which plugins and subpages each holds.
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
  - docs/mcbarbatos/
  - docs/mcseere/
  - docs/mcvassago/
  - docs/mcipos/
  - docs/mcnaberius/
  - docs/mcbelial/
  - docs/mcvalac/
updated: 2027-01-01
---

# Org Sections

## Structure

| Path | Holds |
|------|-------|
| `docs/mcengine/` | Org page, `mclibs/` with modules and logs, and `gradle-plugin/` (`getting-started`, `conventions`, `configuration`, `publishing`, `migrating`, `logs`), `server-axum/`, `actions/` |
| `docs/mcoriax/` | `mcidentity/` (`features`, `commands`, `storage`, `installation`, modules, logs, `extensions/` and more), `mcidentity-professions/` (with `profession/` and `extension/mcidentity-profession-examples/`) and `mcidentity-{sigils,skills,rune,cosmetic,perks}/` |
| `docs/mcclauneck/` | `mceconomy/`, `mceconomy-market/` and `mceconomy-slayer-rewards/`, each with modules and logs |
| `docs/mcpaimon/` | `mcagents/` with modules and logs, and `mcagents-{chat,npc}/` |
| `docs/mcbelith/` | `mcpass/` with modules and logs |
| `docs/mcrealm/` | `mcrealm/` with `api/`, `common/`, `bukkit/`, `logs/` |
| `docs/mcmultiverse/` | `mcmultiverse/` with `api/`, `common/`, `bukkit/`, `logs/` |
| `docs/mcbarbatos/` | `mcparty/` with `api/`, `common/`, `bukkit/`, `logs/` |
| `docs/mcseere/`, `docs/mcvassago/`, `docs/mcipos/`, `docs/mcnaberius/`, `docs/mcbelial/`, `docs/mcvalac/` | `mcpackage/`, `mclog/`, `mcstory/`, `mcmembership/`, `mcachievement/` and `mcbackpack/`: one page and logs each |
| `docs/{org}/extension/` | Redirect stubs to the addresses the plugins have now |
| `docs/github/`, `docs/gitlab/`, `docs/mcengine/{github,gitlab}/` | Redirect stubs to `/mcengine/mclibs/common/` and the MCLibs change log, because the libraries joined MCLibs 0.2.0 |
| `docs/mcengine/server-expressjs/` | Redirect stubs to `/mcengine/server-axum/`, the name of the central server since 1.0.0 |

## Rules and Invariants

- Every plugin with a repository that has `skills/` also has `skills/` and `skill/{skill-id}/` pages, written by a script: [Copy the Skills](../skills/copy-the-skills/SKILL.md).
- Every plugin with a repository also has a `LICENSE/` page, written by a script and linked from the buttons of its page: [Copy the Licenses](../skills/copy-the-licenses/SKILL.md).
- Each org also has styles in `docs/css/{org}/` and partials in `docs/partials/{org}/` where it needs them: [[site-layout]].
- Add a plugin or org with [Add Plugin Pages](../skills/add-plugin-pages/SKILL.md).
