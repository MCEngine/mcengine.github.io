---
name: 2026-12-24 Version Check Releases
description: Every plugin page follows the releases that add the version check, and the MCLibs pages explain it.
tags:
  - agents/history
date: 2026-12-24
---

# 2026-12-24 Version Check Releases

## Summary

MCLibs 0.5.0 lets every plugin compare its version with the tags of its own repository. Nineteen plugins released a version that uses it, with a `version check` command and one check after every server start.

## Changes

- Added: a change log page for each new version, with its entry in every version list.
- Added: the version check on the page of each plugin, with its permission node, and the token setting where the repository is private.
- Added: a section about the version check on the MCLibs page, and the git provider on its module pages.
- Updated: versions, and the requirement of MCLibs 0.5.0.
- Regenerated: the skill pages, with the new `mclibs-check-version`, and the profession pages.

## Verification

- `python3 scripts/check_links.py` reported 0 problems.
- Six pages opened in a browser at 1330 and 390 pixels without a page error or sideways scrolling.

## Related

- [[site-layout]]
- [[org-sections]]
