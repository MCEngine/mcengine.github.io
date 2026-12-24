---
name: 2026-12-24 Minecraft 26.4 Releases
description: Every plugin page follows the releases for Minecraft 26.4, and the central server pages moved to server-axum.
tags:
  - agents/history
date: 2026-12-24
---

# 2026-12-24 Minecraft 26.4 Releases

## Summary

Every plugin released a version for Minecraft 26.4 that needs MCLibs 0.4.0, which brings the runtime libraries for all of them. The central server was rewritten in Rust and renamed to `server-axum`.

## Changes

- Added: a change log page for each new version, with its entry in every version list.
- Updated: versions, requirements and database driver texts. Pages name Minecraft 26.3 and 26.4, and 26.3 for Folia, which has no 26.4 version yet.
- Moved: `/mcengine/server-expressjs/**` to `/mcengine/server-axum/**`, with redirect stubs at the old addresses. `scripts/skills/copy_skills.py` reads the repository folder `server-axum`.
- Updated: the MCRealm page lists PostgreSQL, MySQL, MariaDB and MongoDB beside the central server.
- Regenerated: the skill pages and the profession pages.

## Verification

- `python3 scripts/check_links.py` reported 0 problems.
- Five pages and one redirect opened in a browser at 1330 and 390 pixels without a console error.

## Related

- [[site-layout]]
- [[org-sections]]
