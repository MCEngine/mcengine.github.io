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
  - "[[0007-every-plugin-below-its-org]]"
source-paths:
  - docs/
updated: 2027-01-01
---

# Site Layout

`docs/` is served by GitHub Pages, so `docs/x/index.html` is `/x/`. Every folder has its own `index.html`. The site is the one docs site for every MCEngine family org: [[0001-one-site-for-every-org]].

## URL Layout

| Path | Page |
|------|------|
| `/` | Hub: one card per org |
| `/important/` | Site wide notices |
| `/license/` | The open core and the commercial license, explained, with both texts |
| `/{org}/` | Org page: every plugin of the org |
| `/{org}/{plugin}/**` | A plugin, such as `/mcoriax/mcidentity/` or `/mcengine/gradle-plugin/` |
| `/{org}/{plugin}/{module}/` | One page per module the plugin has: `api`, `common`, `bukkit`, `tools` |
| `/{org}/{plugin}/logs/` and `logs/{major}/{minor}/{patch}/` | Change log: latest, and one permalink per version |
| `/{org}/{plugin}/skills/` | The list of the plugin's skills |
| `/{org}/{plugin}/skill/{skill-id}/` | One skill, with each of its files in a block to copy |
| `/{org}/{plugin}/LICENSE/` | The full license text of the plugin, in one block |
| `/{org}/{plugin}/extensions/` | The extensions of a plugin that has some, such as `/mcoriax/mcidentity/extensions/` |
| `/{org}/{plugin}/extension/{extension-id}/**` | An extension: a jar that only adds content to that plugin. Same subpages as a plugin |

The folder of a plugin or an extension is its repository name (`mcidentity-skills`, `mceconomy-market`): [[0007-every-plugin-below-its-org]].

Redirect stubs stay at every address that was published before: `/github/`, `/gitlab/`, `/mcengine/{github,gitlab}/`, `/mcengine/server-expressjs/**`, `/mcoriax/mcidentity/profession/{code}/`, every address that moved from `/mcoriax/mcidentity/` to `/mcoriax/mcidentity-professions/`, and every address under `/{org}/extension/`.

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
| `docs/css/skill/skill.css`, `docs/js/copy.js` | Style of the skill and license pages, and the copy buttons |
| `scripts/{org}/` | Page generators: [[profession-generator]] |
| `scripts/plugin_pages.py` | The plugins of the site and the page template that the two copy scripts share |
| `scripts/license/copy_licenses.py` | Writes the license pages: [Copy the Licenses](../skills/copy-the-licenses/SKILL.md) |
| `scripts/skills/copy_skills.py` | Writes the skill pages: [Copy the Skills](../skills/copy-the-skills/SKILL.md) |
| `scripts/check_links.py` | Checks every link and page depth |
| `DESIGN.md` | Silver Glass design system, the source of truth for tokens and components |
| `wiki/` | Human docs: requirements, API, environment, system |

## Rules and Invariants

- One page is one folder with an `index.html`.
- A link to a page ends in `/`, or in `/#anchor`, and never names `index.html`. `site.js` also drops the file name from the address bar.
- Prefer editing shared partials over duplicating markup.
- Page markup and head: [[page-template]]. Content limits: [[public-contract-only]] and [[site-conventions]].
