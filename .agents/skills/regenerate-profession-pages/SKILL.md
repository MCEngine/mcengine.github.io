---
name: regenerate-profession-pages
description: Re-runs the MCIdentityProfessions page generator after the bundled professions or the EXP action catalog change.
metadata:
  tags: agents/skill area/scripts
  related: "profession-generator"
  updated: "2027-01-01"
---

# Regenerate Profession Pages

Outcome: `docs/mcoriax/mcidentity-professions/profession/` and `docs/mcoriax/mcidentity-professions/extension/mcidentity-profession-examples/` match the generator data.

## When to Use

- MCIdentityProfessionExamples released a version, or its professions or `scripts/mcoriax/exp_actions.py` changed.

## Prerequisites

- `python3` available.

## Steps

1. Edit the data in `scripts/mcoriax/generate_professions.py` or `scripts/mcoriax/exp_actions.py`.
2. Run the generator from the repository root.
   ```bash
   python3 scripts/mcoriax/generate_professions.py
   ```

## Verification

- Preview the generated pages: [Preview the Site](../preview-the-site/SKILL.md).

## Related

- [[profession-generator|Profession Generator]]
