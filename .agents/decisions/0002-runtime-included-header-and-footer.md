---
name: 0002 Runtime-Included Header and Footer
description: Header and footer are shared partials injected client-side so navigation lives in one file.
tags:
  - agents/decision
date: 2026-07-05
status: accepted
related:
  - "[[page-template]]"
---

# 0002 Runtime-Included Header and Footer

## Context

Hard-coded navigation in every page would drift.

## Decision

Pages contain `#site-header` and `#site-footer` placeholders that `docs/js/site.js` fills from `docs/partials/`.

## Consequences

Pages must be served over HTTP, not `file://`. Nav changes are made in partials.

## Evidence

- Commit `13de118` (2026-07-05); `DESIGN.md` principle 5
