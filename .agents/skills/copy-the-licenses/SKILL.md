---
name: copy-the-licenses
description: Writes the license page of every plugin from the LICENSE file of its repository. Use when a LICENSE changes or a new plugin gets pages.
metadata:
  tags: agents/skill area/site
  related: "site-layout"
  updated: "2026-12-26"
---

# Copy the Licenses

Outcome: `/{org}/{plugin}/LICENSE/` shows the text of the `LICENSE` file of the plugin.

## When to Use

- A repository added or changed its `LICENSE`, or a new plugin gets pages.

## Prerequisites

- The plugin repositories side by side in one folder, each named as in `PLUGINS` of `scripts/plugin_pages.py`, such as `mclibs`.
- The page of the plugin on the site exists.

## Steps

1. Run the script with that folder. A repository that is not there keeps its page.
   ```bash
   python3 scripts/license/copy_licenses.py ../
   ```
2. Read the output: it names the kind of license it found. A file without terms, or no file, gives a page that says so.
3. Add `<a class="btn" href="LICENSE/">License</a>` to the buttons of a new plugin's page.
4. When the kind of a license changed, move the plugin on `docs/license/index.html`.

## Verification

- `python3 scripts/check_links.py` reports 0 problems: [Preview the Site](../preview-the-site/SKILL.md).
