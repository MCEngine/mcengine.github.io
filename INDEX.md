# Repository Index

This file is the entry point for any agent working in this repository. Read it
first, then [`AGENTS.md`](AGENTS.md) and [`DESIGN.md`](DESIGN.md), before making
changes. Keep it accurate whenever files or directories are added, removed, or
restructured.

`mcengine.github.io` is the one static documentation website for every MCEngine family
org, served by GitHub Pages from `docs/`. Each org has a section under `/{org}/`, with
main plugins at `/{org}/{plugin}/` and extensions at `/{org}/extension/{plugin}/`. The
layout and how to add pages are in
[`.agents/architecture/website.md`](.agents/architecture/website.md).

## Root Files

| Path | Purpose |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Universal pointer to the portable `.agents/` instruction set. |
| [`.agents/`](.agents/) | Portable agent instruction set (rules, git workflow, architecture). See [`.agents/INDEX.md`](.agents/INDEX.md). |
| [`DESIGN.md`](DESIGN.md) | Silver Glass design system — source of truth for the visual language. |
| [`INDEX.md`](INDEX.md) | This file. |
| [`LICENSE`](LICENSE) | Repository license. |

## Documentation (`wiki/`)

| Path | Purpose |
|---|---|
| [`wiki/requirements.md`](wiki/requirements.md) | Project requirements. |
| [`wiki/api.md`](wiki/api.md) | Runtime include contract and shared-asset URLs. |
| [`wiki/environment.md`](wiki/environment.md) | Hosting and local-preview environment. |
| [`wiki/system.md`](wiki/system.md) | Site architecture. |

## Design System Assets (`docs/css`, `docs/js`, `docs/partials`)

| Path | Purpose |
|---|---|
| `docs/css/shared/main.css` | `:root` design tokens + base element styles. |
| `docs/css/shared/layout.css` | Header, nav, footer, breadcrumbs, container. |
| `docs/css/shared/components.css` | Cards, accordions, tables, badges, buttons, callouts, deflist. |
| `docs/css/home/home.css` | Hub, org and card grid pages. |
| `docs/css/repo/repo.css` | Library, plugin and module pages. |
| `docs/css/logs/logs.css` | Change-log layout, version list and product picker. |
| `docs/css/{org}/` | Styles only that org's pages use: `mcoriax/`, `mcbelith/`, `mcclauneck/`, `mcpaimon/`. |
| `docs/js/site.js` | Runtime include loader (partials per scope, active nav, mobile menu, log picker, favicon, year). |
| `docs/partials/header.html`, `footer.html` | Hub and site wide pages. |
| `docs/partials/{scope}/` | Header, footer and shared log list per org or org plugin. |

## Site Pages (`docs/`, served by GitHub Pages)

| Path | Purpose |
|---|---|
| `docs/index.html` | `/`: hub, one card per org. |
| `docs/important/index.html` | `/important/`: contributing, open-core policy, support, AI-usage notice. |
| `docs/mcengine/` | MCEngine: org page, `github/` and `gitlab/` libraries with logs, and `gradle-plugin/` (overview, getting-started, conventions, configuration, publishing, migrating, logs). |
| `docs/mcoriax/` | MCOriax: `mcidentity/` (features, professions, commands, modules, logs, ...) and `extension/mcidentity-{skill,rune,cosmetic,perks}/`. |
| `docs/mcclauneck/` | MCClauneck: `mceconomy/` and `extension/{mcmarket,mcslayer-rewards}/`, each with modules and logs. |
| `docs/mcpaimon/` | MCPaimon: `mcagents/` with modules and logs, and `extension/{mcagents-chat,mcagents-npc}/`. |
| `docs/mcbelith/` | MCBelith: `mcpass/` with modules and logs. |
| `docs/mcrealm/` | MCRealm: `mcrealm/` with `api/`, `common/`, `bukkit/`. |
| `docs/mcmultiverse/` | MCMultiverse: `mcmultiverse/` with `api/`, `common/`, `bukkit/`. |
| `docs/github/`, `docs/gitlab/` | Redirect stubs to `/mcengine/github/` and `/mcengine/gitlab/`. |

## Scripts

| Path | Purpose |
|---|---|
| `scripts/mcoriax/generate_professions.py` | Regenerates `docs/mcoriax/mcidentity/profession/` from the bundled profession data. |
| `scripts/mcoriax/exp_actions.py` | The EXP action catalog the generator reads. |

## Legacy Shared Assets (imported by external sites)

These predate the Silver Glass system and remain at stable URLs because the sites
that have not moved here import them directly. Do not move or break them.

| Path | Imported as |
|---|---|
| `docs/styles/main/style.css` | `https://mcengine.github.io/styles/main/style.css` |
| `docs/styles/important/main.css` | `https://mcengine.github.io/styles/important/main.css` |
| `docs/scripts/main/script.js` | `https://mcengine.github.io/scripts/main/script.js` |

## Shared Asset Consumers

When a legacy shared asset path changes, update every consumer below in the same
change set:

* `MCValac/mcvalac.github.io` — https://mcvalac.github.io/
* `MCShot/mcshot.github.io` — https://mcshot.github.io/
* `MCHaagenti/mchaagenti.github.io` — https://mchaagenti.github.io/
