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
source-paths:
  - docs/
updated: 2026-12-05
---

# Site Layout

`docs/` is served by GitHub Pages, so `docs/x/index.html` is `/x/`. Every folder has its own `index.html`. The site is the one docs site for every MCEngine family org: [[0001-one-site-for-every-org]].

## URL Layout

| Path | Page |
|------|------|
| `/` | Hub: one card per org |
| `/important/` | Site wide notices |
| `/{org}/` | Org page: its main plugins and extensions |
| `/{org}/{plugin}/**` | A main plugin, such as `/mcoriax/mcidentity/` or `/mcengine/gradle-plugin/` |
| `/{org}/{plugin}/{module}/` | One page per module the plugin has: `api`, `common`, `bukkit`, `tools` |
| `/{org}/{plugin}/logs/` and `logs/{major}/{minor}/{patch}/` | Change log: latest, and one permalink per version |
| `/{org}/extension/` | The extensions of the org's main plugin |
| `/{org}/extension/{plugin}/**` | An extension (a plugin that needs a main plugin), with the same subpages as a main plugin |

A plugin name is its repository name (`mcidentity-skill`, `mceconomy-market`). The old paths `/github/`, `/gitlab/`, `/mcclauneck/extension/mcmarket/` and `/mcclauneck/extension/mcslayer-rewards/` keep redirect stubs.

## Structure

| Path | Role |
|------|------|
| `docs/index.html` | Hub |
| `docs/important/index.html` | Site wide notices |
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
- Prefer editing shared partials over duplicating markup.
- Page markup and head: [[page-template]]. Content limits: [[public-contract-only]] and [[site-conventions]].
