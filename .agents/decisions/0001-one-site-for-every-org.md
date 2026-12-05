---
name: 0001 One Site for Every Org
description: This repository is the one documentation site for every MCEngine family org, and the old per-org sites only redirect here.
tags:
  - agents/decision
date: 2026-12-03
status: accepted
related:
  - "[[site-layout]]"
---

# 0001 One Site for Every Org

## Context

Each org had its own GitHub Pages site.

## Decision

Serve every org's docs from `docs/{org}/` in this repository, with one shared theme, loader and hub. Old org sites and the `/github/` and `/gitlab/` paths redirect.

## Consequences

Pages for all orgs share `docs/css/shared/` and `docs/js/site.js`. New orgs are added here.

## Evidence

- Commits `3c4b027` to `1ca5d62` (2026-12-03); [[site-layout]]
