---
name: 2026-12-22 Plugin Optimization Pages
description: Updated the plugin pages for the releases that need the shared MCLibs plugin, and added the MCLibs pages.
tags:
  - agents/history
  - area/site
date: 2026-12-22
---

# 2026-12-22 Plugin Optimization Pages

## Summary

Every plugin moved its shared code into the MCLibs server plugin and now requires it. The pages say so, name the new versions and list what changed for server owners and developers.

## Changes

- Added: `docs/mcengine/mclibs/` with the pages `api/`, `common/`, `bukkit/` and `logs/`, its card on the MCEngine page and its links in the MCEngine header and footer.
- Updated: `docs/mcengine/gradle-plugin/` for 0.3.0, with its code blocks rewritten as prose: [[public-contract-only]].
- Updated: the MCRealm and MCMultiverse pages for 0.3.0, each with its first change log page.
- Updated: the MCAgents pages for 7.0.0 and the MCAgentsChat pages for 0.8.0, with their change logs and without code blocks.
- Updated: the MCEconomy pages for 3.0.0. The overview still described wallets per MCIdentity character; wallets belong to the player.
- Rewritten: the MCIdentity pages for 6.0.0. They still described version 4.7 with identities, identity items, aliases and stored inventories; a player has one character and wears one profession. The profession pages now say that a profession's stat values are not applied when it is worn.
- Rewritten: the overviews of MCIdentitySkills, MCIdentityRune and MCIdentityCosmetic. They still described data per identity; slots and cosmetics belong to the player, and MythicMobs is optional.
- Updated: the MCEconomyMarket and MCEconomySlayerRewards overviews and module pages for 3.0.0. They still required MCIdentity and paid a character; money belongs to the player.
- Rewritten: the MCPass overview for 0.11.0. It described 0.4.0 with passes per identity, table columns and Java code; passes belong to the player and can sell levels.
- Updated: the module pages of MCPass 0.11.0, MCIdentitySkills 0.10.0, MCIdentityRune 0.8.0 and MCIdentityCosmetic 0.7.0, without code blocks.
- Added: change log pages for those four releases and for MCEconomyMarket and MCEconomySlayerRewards 3.0.0. Each says which older versions have no page.
- Moved: every extension folder to a short name, `mcclauneck/extension/{market,slayer-rewards}`, `mcoriax/extension/{skills,rune,cosmetic,perks}` and `mcpaimon/extension/{chat,npc}`, with redirect stubs at every address published before: [[0006-short-extension-addresses]].
- Renamed: MCMarket is MCEconomyMarket, MCSlayerRewards is MCEconomySlayerRewards and MCIdentitySkill is MCIdentitySkills. Entries of releases made under the old names keep those names.
- Changed: links end in a slash instead of naming `index.html`, and `docs/js/site.js` removes that file name from the address bar.
- Updated: the MCClauneck page. It still described wallets per MCIdentity character.
- Fixed: the release tag "Fixed" uses the existing `log-tag--improve` style; the class it named does not exist.
- Removed: `docs/mcpaimon/extension/mcagents-chat/api/`, because MCAgentsChat no longer has that module.

## Verification

- Every internal link and every closing tag under `docs/` was checked with a script: no problem found.
- The new pages were opened in a browser over HTTP: header and footer load, no console error.
- A browser crawl of every page over HTTP found no broken link, and the old addresses redirect to the new ones.
