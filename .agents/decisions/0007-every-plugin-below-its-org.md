---
name: 0007 Every Plugin Below Its Org
description: Plugins that build on another plugin sit beside it at their repository name, extension means a jar that only adds content, and skills get pages of their own.
tags:
  - agents/decision
date: 2026-12-24
status: accepted
related:
  - "[[site-layout]]"
  - "[[0006-short-extension-addresses]]"
---

# 0007 Every Plugin Below Its Org

## Context

MCIdentitySkills, MCEconomyMarket and the like are plugins of their own, but their pages sat under `/{org}/extension/`. The folder names were short, so an address did not name its repository. Skills of the plugins had no place on the site, although two repositories are private and nobody outside can read them there. owen chose the new addresses.

## Decision

- Every plugin is at `/{org}/{plugin}/`, and the folder is the repository name.
- An extension is a jar that only adds content to one plugin. It is at `/{org}/{plugin}/extension/{extension-id}/`, and `/{org}/{plugin}/extensions/` lists them. MCIdentityProfessionExamples is the first.
- `/{org}/{plugin}/skills/` lists the skills and `/{org}/{plugin}/skill/{skill-id}/` shows one, in blocks that copy with one button. `scripts/skills/copy_skills.py` writes them from the repositories.
- Skill pages show code. They are the only pages that do.

## Consequences

- Replaces [[0006-short-extension-addresses]]. Its rule that links end in `/` stays.
- Every old address keeps a redirect stub.
- Skills of the private plugins are public on the site. They hold the public contract only.
- A change to a skill needs a new run of the script.

## Evidence

- `scripts/skills/copy_skills.py`, `docs/mcoriax/`; [[site-layout]]
