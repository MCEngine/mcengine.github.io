---
name: add-plugin-pages
description: Adds the pages of a new plugin, extension or org to the documentation site, with cards, partials and module pages. Use when a plugin or org gets documented here.
metadata:
  tags: agents/skill area/site
  related: "site-layout page-template public-contract-only"
  updated: "2026-12-26"
---

# Add Plugin Pages

Outcome: the plugin is reachable from its org page, with one page per module and a change log.

## When to Use

- A main plugin, an extension or a new org must be documented.

## Steps

1. Create the page at `docs/{org}/{plugin}/index.html`, with the repository name as the folder. An extension, a jar that only adds content to one plugin, goes to `docs/{org}/{plugin}/extension/{extension-id}/index.html` with a card on `docs/{org}/{plugin}/extensions/index.html`.
2. Add a card on `docs/{org}/index.html`. A new org also gets a card on `docs/index.html`, and `docs/partials/{org}/header.html` and `footer.html`.
3. Add one page per module the plugin has, at `{plugin}/{module}/`: what it holds, and for a published module its coordinates and Gradle `compileOnly` block. List them in a Modules section on the plugin page.
4. Build every page from [[page-template]] and keep to [[public-contract-only]].
5. Add the plugin to `PLUGINS` in `scripts/plugin_pages.py`, copy its skills with [Copy the Skills](../copy-the-skills/SKILL.md), and link `skills/` from its page. Write and link its `LICENSE/` page with [Copy the Licenses](../copy-the-licenses/SKILL.md), and add it to `docs/license/index.html`.
6. Add the first change log entry: [Add a Change Log Entry](../add-changelog-entry/SKILL.md).

## Verification

- Preview the site and click the new pages: [Preview the Site](../preview-the-site/SKILL.md).

## Related

- [[org-sections|Org Sections]]
