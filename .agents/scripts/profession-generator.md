---
name: Profession Generator
description: The Python scripts under scripts/mcoriax that generate the MCIdentity profession pages.
tags:
  - agents/domain
  - area/scripts
related:
  - "[Regenerate Profession Pages](../skills/regenerate-profession-pages/SKILL.md)"
  - "[[public-contract-only]]"
source-paths:
  - scripts/mcoriax/
  - docs/mcoriax/mcidentity/profession/
updated: 2026-12-05
---

# Profession Generator

## Structure

| Path | Role |
|------|------|
| `scripts/mcoriax/generate_professions.py` | Renders the profession listing page and one detail page per bundled profession into `docs/mcoriax/mcidentity/profession/` |
| `scripts/mcoriax/exp_actions.py` | The EXP action catalog the generator reads and renders on the listing page |

## Rules and Invariants

- The profession data inside the generator is a normalised copy of the plugin's default `professions/*.yml` resources. Re-run it when the bundled professions or the action catalog change: [Regenerate Profession Pages](../skills/regenerate-profession-pages/SKILL.md).
- Generated pages contain no code; profession file examples are plain tables: [[public-contract-only]].
- Edit the scripts, not the generated pages.
