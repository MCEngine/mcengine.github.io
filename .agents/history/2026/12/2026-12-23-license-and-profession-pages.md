---
name: 2026-12-23 License and Profession Pages
description: Added the license page and the pages of MCIdentityProfessionExamples, and moved the GitHub and GitLab pages to MCLibs.
tags:
  - agents/history
date: 2026-12-23
---

# 2026-12-23 License and Profession Pages

## Summary

The owner asked for a license page at `/license/`, moved the GitHub, GitLab and Discord libraries into MCLibs, and moved the 21 professions out of MCIdentity into an add-on.

## Changes

- `/license/` explains both licenses and holds both texts. Every footer links it. The hub header does not, because one more link makes it collapse into a menu at 1280 pixels.
- `/mcoriax/extension/profession-examples/` holds the add-on and one page per profession. The former addresses redirect. The generator writes all of them, and holds the page wording again, which had only been changed by hand.
- `/mcengine/github/` and `/mcengine/gitlab/` redirect to the MCLibs `common` page, which describes the clients.
- Change logs, versions and coordinates for MCLibs 0.2.0, MCIdentity 6.1.0, MCIdentitySkills 0.11.1, MCIdentityRune 0.8.1, MCIdentityCosmetic 0.7.1, MCEconomy, MCEconomyMarket and MCEconomySlayerRewards 3.0.1, MCPass 0.11.1, MCRealm and MCMultiverse 0.4.0.

## Verification

- Every internal link and redirect resolves, checked by a script over `docs/`.
- Eight pages load without a console error, and `/license/` fits a 390 pixel screen.
