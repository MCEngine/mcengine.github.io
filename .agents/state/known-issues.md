---
name: Known Issues
description: Known bugs, limitations, and technical debt currently present in the repository.
tags:
  - agents/state
updated: 2026-12-24
---

# Known Issues

## Two themes coexist ^two-themes

- **Where:** `docs/styles/`, `docs/scripts/` and `docs/css/shared/`
- **Symptom:** the legacy theme is kept for external importers while pages use the shared theme.
- **Evidence:** [[legacy-shared-assets]]
