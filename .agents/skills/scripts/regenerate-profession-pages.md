---
name: Regenerate Profession Pages
description: Re-runs the MCIdentity profession page generator after the bundled professions or the EXP action catalog change.
tags:
  - agents/skill
  - area/scripts
related:
  - "[[profession-generator]]"
updated: 2026-12-05
---

# Regenerate Profession Pages

Outcome: `docs/mcoriax/mcidentity/profession/` matches the generator data.

## When to Use

- The bundled professions or `scripts/mcoriax/exp_actions.py` changed.

## Prerequisites

- `python3` available.

## Steps

1. Edit the data in `scripts/mcoriax/generate_professions.py` or `scripts/mcoriax/exp_actions.py`.
2. Run the generator from the repository root.
   ```bash
   python3 scripts/mcoriax/generate_professions.py
   ```

## Verification

- Preview the generated pages: [[preview-the-site]].

## Related

- [[profession-generator|Profession Generator]]
