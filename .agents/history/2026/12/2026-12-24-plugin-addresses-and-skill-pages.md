---
name: 2026-12-24 Plugin Addresses and Skill Pages
description: Every plugin moved to an address with its repository name, skills got pages to copy, and six orgs joined the site.
tags:
  - agents/history
date: 2026-12-24
---

# 2026-12-24 Plugin Addresses and Skill Pages

## Summary

Plugins that sat under `/{org}/extension/` moved beside their main plugin, and the word extension now means a jar that adds content to one plugin. The skills of every repository have pages with a copy button. MCPackage, MCLog, MCStory, MCMembership, MCAchievement and MCBackpack have pages here for the first time.

## Changes

- Moved: the pages of MCIdentitySkills, MCIdentityRune, MCIdentityCosmetic, MCIdentityPerks, MCEconomyMarket, MCEconomySlayerRewards, MCAgentsChat, MCAgentsNPC and MCIdentityProfessionExamples. Redirect stubs stay at the old addresses.
- Added: `skills/` and `skill/{skill-id}/` pages, `/mcoriax/mcidentity/extensions/`, `/mcengine/actions/`, six org sections, `scripts/skills/copy_skills.py`, `scripts/check_links.py`, `docs/js/copy.js` and `docs/css/skill/skill.css`.
- Updated: change logs and texts for the releases in which each plugin got one class for its whole API.
- Removed: tracked Python bytecode.

## Verification

- `python3 scripts/check_links.py` reported 0 problems.
- Pages were opened in a browser at desktop and phone width, and a skill was copied with its button.

## Related

- [[0007-every-plugin-below-its-org]]
