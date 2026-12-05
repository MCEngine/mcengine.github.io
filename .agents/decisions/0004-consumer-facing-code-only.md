---
name: 0004 Consumer-Facing Code Only
description: Pages show a module's public contract and never its internal source.
tags:
  - agents/decision
date: 2026-07-19
status: accepted
related:
  - "[[public-contract-only]]"
---

# 0004 Consumer-Facing Code Only

## Context

The site is public documentation for users and integrators.

## Decision

Allow code blocks only for public API calls, build configuration and artifact coordinates; describe everything else in prose.

## Consequences

Pages stay valid when internals change.

## Evidence

- Commit `5da96ec` (2026-07-19); [[public-contract-only]]
