---
name: Site Layout
description: The URL layout of the MCEngine documentation site and the file layout under docs/ that produces it.
tags:
  - agents/domain
  - area/architecture
related:
  - "[[page-template]]"
  - "[[org-sections]]"
  - "[[0001-one-site-for-every-org]]"
  - "[[0006-short-extension-addresses]]"
source-paths:
  - docs/
updated: 2026-12-23
---

# Site Layout

`docs/` is served by GitHub Pages, so `docs/x/index.html` is `/x/`. Every folder has its own `index.html`. The site is the one docs site for every MCEngine family org: [[0001-one-site-for-every-org]].

## URL Layout

| Path | Page |
|------|------|
| `/` | Hub: one card per org |
| `/important/` | Site wide notices |
| `/license/` | The open core and the commercial license, explained, with both texts |
| `/{org}/` | Org page: its main plugins and extensions |
| `/{org}/{plugin}/**` | A main plugin, such as `/mcoriax/mcidentity/` or `/mcengine/gradle-plugin/` |
| `/{org}/{plugin}/{module}/` | One page per module the plugin has: `api`, `common`, `bukkit`, `tools` |
| `/{org}/{plugin}/logs/` and `logs/{major}/{minor}/{patch}/` | Change log: latest, and one permalink per version |
| `/{org}/extension/` | The extensions of the org's main plugin |
| `/{org}/extension/{plugin}/**` | An extension (a plugin that needs a main plugin), with the same subpages as a main plugin |

A main plugin's folder is its repository name (`mcidentity`). An extension's folder is its plugin name without the main plugin's name (`MCIdentitySkills` is `skills`, `MCEconomyMarket` is `market`, `MCAgentsChat` is `chat`): [[0006-short-extension-addresses]].

Redirect stubs stay at every address that was published before: `/github/`, `/gitlab/`, `/mcengine/{github,gitlab}/`, `/mcoriax/mcidentity/profession/{code}/`, and under `extension/` the folders `mcmarket`, `mcslayer-rewards`, `mcidentity-{skill,rune,cosmetic,perks}` and `mcagents-{chat,npc}`.

## Structure

| Path | Role |
|------|------|
| `docs/index.html` | Hub |
| `docs/important/index.html` | Site wide notices |
| `docs/license/index.html` | License page. Its texts copy the `LICENSE` files of the plugin repositories, so it changes with them |
| `docs/css/shared/` | The one theme: `main.css` (tokens), `layout.css`, `components.css` |
| `docs/css/{home,logs,repo}/` | Shared section styles any org may use |
| `docs/css/{org}/{folder}/` | Styles only one org's pages use |
| `docs/js/site.js` | Runtime include loader |
| `docs/partials/header.html`, `footer.html` | Hub and site wide pages |
| `docs/partials/{scope}/` | `header.html`, `footer.html` and `logs-nav.html` where a family shares one version list; scope is an org or org/plugin |
| `docs/{org}/` | Org pages: [[org-sections]] |
| `docs/styles/`, `docs/scripts/` | Legacy single-file theme: [[legacy-shared-assets]] |
| `scripts/{org}/` | Page generators: [[profession-generator]] |
| `DESIGN.md` | Silver Glass design system, the source of truth for tokens and components |
| `wiki/` | Human docs: requirements, API, environment, system |

## Rules and Invariants

- One page is one folder with an `index.html`.
- A link to a page ends in `/`, or in `/#anchor`, and never names `index.html`. `site.js` also drops the file name from the address bar.
- Prefer editing shared partials over duplicating markup.
- Page markup and head: [[page-template]]. Content limits: [[public-contract-only]] and [[site-conventions]].
