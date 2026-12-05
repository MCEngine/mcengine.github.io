---
name: Add a Change Log Entry
description: Adds the change log page for a new plugin version X.Y.Z and updates the version list. Use when a documented plugin releases a version.
tags:
  - agents/skill
  - area/site
related:
  - "[[site-layout]]"
  - "[[page-template]]"
  - "[[public-contract-only]]"
updated: 2026-12-05
---

# Add a Change Log Entry

Outcome: `/{plugin}/logs/{X}/{Y}/{Z}/` exists and the version list and latest log mirror it.

## When to Use

- A documented plugin releases version `X.Y.Z`, or its pages change in the same piece of work.

## Steps

1. Create `{plugin}/logs/X/Y/Z/index.html`, copying the newest version page.
2. Make `{plugin}/logs/index.html` mirror it.
3. Update the version list: inline on the page for a single plugin, or the one `docs/partials/{scope}/logs-nav.html` for a family that shares a picker (MCIdentity, MCAgents). In that partial the newest entry links the log index and names its own page in `data-permalink`; an extension's list names its log folder in `data-logs`.
4. Describe what changed for users and integrators only: [[public-contract-only]].
5. Update version chips, coordinates and module pages affected by the release.

## Verification

- Preview the site and open the new log, the latest log and the version picker: [[preview-the-site]].

## Related

- [[add-plugin-pages|Add Plugin Pages]]
