---
name: 2026-12-24 Run by Default Releases
description: The pages follow the releases without an enable key, and MCRealm with SQLite as its default storage.
tags:
  - agents/history
date: 2026-12-24
---

# 2026-12-24 Run by Default Releases

## Summary

Nineteen plugins run as soon as they are installed. No install page asks for `enable: true` anymore.

## Changes

- Updated: the install steps of every plugin, and the storages of MCRealm, which start with SQLite.
- Added: a warning on the MCRealm and MCMultiverse pages that the first join clears what a player carries.
- Added: a change log page for each new version, with its entry in every version list.
- Regenerated: the skill pages and the profession pages.

## Verification

- `python3 scripts/check_links.py` reported 0 problems.
