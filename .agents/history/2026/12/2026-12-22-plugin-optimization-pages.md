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

## Verification

- Every internal link and every closing tag under `docs/` was checked with a script: no problem found.
- The new pages were opened in a browser over HTTP: header and footer load, no console error.
