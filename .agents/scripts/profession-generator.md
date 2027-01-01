---
name: Profession Generator
description: The Python scripts under scripts/mcoriax that generate the profession pages of MCIdentityProfessions and its examples add-on.
tags:
  - agents/domain
  - area/scripts
related:
  - "[Regenerate Profession Pages](../skills/regenerate-profession-pages/SKILL.md)"
  - "[[public-contract-only]]"
source-paths:
  - scripts/mcoriax/
  - docs/mcoriax/mcidentity-professions/profession/
  - docs/mcoriax/mcidentity-professions/extension/mcidentity-profession-examples/
updated: 2027-01-01
---

# Profession Generator

## Structure

| Path | Role |
|------|------|
| `scripts/mcoriax/generate_professions.py` | Renders `docs/mcoriax/mcidentity-professions/profession/` (how professions work, with the action reference), `docs/mcoriax/mcidentity-professions/extension/mcidentity-profession-examples/` (the add-on page and one page per profession), and redirects at the former addresses under `docs/mcoriax/mcidentity/profession/` |
| `scripts/mcoriax/exp_actions.py` | The EXP action catalog the generator reads and renders on the listing page |

## Rules and Invariants

- The profession data inside the generator is a normalised copy of the professions in the `settings.yml` of `MCOriax/mcidentity-profession-examples`. Its `VERSION` is the add-on version on the page. Re-run it when those professions or the action catalog change: [Regenerate Profession Pages](../skills/regenerate-profession-pages/SKILL.md).
- Generated pages contain no code; profession file examples are plain tables: [[public-contract-only]].
- Edit the scripts, not the generated pages.
