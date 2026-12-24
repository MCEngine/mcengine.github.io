---
name: 0006 Short Extension Addresses
description: Extension folders drop the main plugin's name, and links end in a slash instead of index.html.
tags:
  - agents/decision
date: 2026-12-23
status: superseded
related:
  - "[[site-layout]]"
---

# 0006 Short Extension Addresses

> [!note] Superseded by [[0007-every-plugin-below-its-org]].

## Context

An extension's address repeated the main plugin's name, such as `/mcoriax/extension/mcidentity-skill/`, and every link named `index.html`, so that file name showed in the address bar.

## Decision

- An extension's folder is its plugin name without the main plugin's name: `/mcoriax/extension/skills/`, `/mcclauneck/extension/market/`.
- Links end in `/`. `docs/js/site.js` removes `index.html` from the address bar when a page is opened with it.
- Every extension address that was published before keeps a redirect stub.

## Consequences

- A page opened straight from disk shows folder listings when a link is followed. Preview the site over HTTP.
- Renaming an extension means moving its folder and adding stubs.

## Evidence

- `docs/js/site.js`, `docs/{org}/extension/`; [[site-layout]]
