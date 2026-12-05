---
name: 0005 Legacy Assets Stay in Place
description: docs/styles and docs/scripts stay at their URLs while other sites import them.
tags:
  - agents/decision
date: 2026-12-03
status: accepted
related:
  - "[[legacy-shared-assets]]"
---

# 0005 Legacy Assets Stay in Place

## Context

Three sites import the old theme files by URL.

## Decision

Leave `docs/styles/` and `docs/scripts/` untouched until those sites move here.

## Consequences

The old theme coexists with `docs/css/shared/`.

## Evidence

- Commit `6b01365` (2026-12-03); [[legacy-shared-assets]]
