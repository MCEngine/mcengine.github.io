---
name: 2026-12-24 Server Jar From bukkit
description: The pages follow the releases that delete platforms/engine and put the server type in MCLibs.
tags:
  - agents/history
date: 2026-12-24
---

# 2026-12-24 Server Jar From bukkit

## Summary

Nineteen plugins and MCLibs deleted `platforms/engine`, and `bukkit` builds their server jar. MCLibs 0.6.0 tells the server type, which MCPackage uses.

## Changes

- Added: a change log page for each new version, with its entry in every version list.
- Updated: versions, the Gradle plugin pages for the new layout, and the requirement of MCLibs 0.6.0 for MCPackage.
- Regenerated: the skill pages, with the new `mclibs-read-server-type`, and the profession pages.

## Verification

- `python3 scripts/check_links.py` reported 0 problems.
