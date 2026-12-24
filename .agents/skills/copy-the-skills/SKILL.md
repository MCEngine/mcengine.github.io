---
name: copy-the-skills
description: Writes the skill pages of the site from the skills/ folders of the plugin repositories. Use when a plugin adds, changes or removes a skill, or a new plugin gets pages.
metadata:
  tags: agents/skill area/site
  related: "site-layout public-contract-only"
  updated: "2026-12-24"
---

# Copy the Skills

Outcome: `/{org}/{plugin}/skills/` lists every skill of the plugin, and each skill has a page with its files ready to copy.

## When to Use

- A repository changed a file under its root folder `skills/`. The folder `.agents/skills/` is for that repository only and is never copied.

## Prerequisites

- The plugin repositories checked out side by side in one folder, each at its released state.
- The plugin is in `PLUGINS` in `scripts/skills/copy_skills.py`, and its page on the site exists.

## Steps

1. Run the script with the folder that holds the repositories. A repository that is not there keeps its pages.
   ```bash
   python3 scripts/skills/copy_skills.py ../
   ```
2. Never edit the pages by hand. Change the skill in its repository, or the script.

## Verification

- Check the links and open one page: [Preview the Site](../preview-the-site/SKILL.md). The copy button must copy the whole file, with its frontmatter.

## Related

- [[0007-every-plugin-below-its-org|Every Plugin Below Its Org]]
