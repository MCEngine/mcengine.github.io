---
name: Known Issues
description: Known bugs, limitations, and technical debt currently present in the repository.
tags:
  - agents/state
updated: 2026-12-05
---

# Known Issues

## Compiled bytecode is tracked ^tracked-pyc

- **Where:** `scripts/mcoriax/__pycache__/exp_actions.cpython-313.pyc`
- **Symptom:** a generated `.pyc` file is committed and the repository has no `.gitignore` rule for `__pycache__/`.
- **Evidence:** `git ls-files scripts`

## Two themes coexist ^two-themes

- **Where:** `docs/styles/`, `docs/scripts/` and `docs/css/shared/`
- **Symptom:** the legacy theme is kept for external importers while pages use the shared theme.
- **Evidence:** [[legacy-shared-assets]]
