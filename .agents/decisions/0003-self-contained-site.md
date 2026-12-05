---
name: 0003 Self-Contained Site
description: The site loads no external fonts, scripts, stylesheets, CDNs, trackers or runtime network calls.
tags:
  - agents/decision
date: 2026-07-19
status: accepted
related:
  - "[[site-conventions]]"
---

# 0003 Self-Contained Site

## Context

The site is public and should be fast, private and CSP-friendly.

## Decision

Ship every asset in the repository and inline small assets as SVG or data URIs. Do not create `.nojekyll`.

## Consequences

Every dependency of a page lives under `docs/`.

## Evidence

- Commit `5da96ec` (2026-07-19); `DESIGN.md` principle 1
