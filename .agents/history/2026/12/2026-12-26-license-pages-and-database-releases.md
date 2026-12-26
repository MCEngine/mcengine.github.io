---
name: License Pages and Database Releases
description: Every plugin has a page with its license text, and the pages follow the releases that moved plugin files into the database.
tags:
  - agents/history
date: 2026-12-26
---

# License Pages and Database Releases

- `/{org}/{plugin}/LICENSE/` is new for all 24 repositories, written by `scripts/license/copy_licenses.py`. `scripts/plugin_pages.py` holds what it shares with `copy_skills.py`. `docs/license/` names every plugin and links the texts.
- MCIdentitySkills, MCIdentityRune, the Gradle plugin and the workflows have no license terms in their repositories, and their pages say so.
- Change logs, versions and texts follow MCLibs 0.12.0, server-axum 1.3.0, gradle-plugin 0.6.0, MCIdentity 8.0.0, MCIdentitySkills 0.18.0, MCIdentityProfessionExamples 0.7.0, MCAgents 10.1.0, MCAgentsChat 0.16.0, MCPackage 0.21.0, MCParty 0.2.0, MCBackpack 4.6.0, MCMultiverse and MCRealm 0.13.0, and MCEconomyMarket and MCEconomySlayerRewards 5.0.0.
- `scripts/mcoriax/generate_professions.py` describes professions as settings and holds the parts of its pages that were edited by hand.
- The skill pages are regenerated.
