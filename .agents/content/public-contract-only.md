---
name: Public Contract Only
description: The rule that site pages document how to use a module and never expose its internal source code.
tags:
  - agents/domain
  - area/content
related:
  - "[[site-conventions]]"
  - "[[0004-consumer-facing-code-only]]"
source-paths:
  - docs/
updated: 2026-12-24
---

# Public Contract Only

This is a public, user-facing documentation site. It documents how to use a module, never how it is built inside.

## Rules and Invariants

- Never copy a module's implementation onto a page: no Java classes, method bodies, internal fields, private helpers or package-internal utilities such as an HTTP client, JSON reader or resolver. ^no-internals-rule
- For each library or plugin show only its public contract: how a consumer depends on it and calls it, public method signatures, parameters and return types, commands, configuration and build settings.
- No code blocks at all (owen, 2026-12-06), except on skill pages, which show the skill files of a repository in full (owen, 2026-12-24): pages explain in prose. Describe how to depend on a module (registry, coordinates, compile only) and how to reach its API in words; names of commands, nodes and config keys may appear inline.
- If an example seems to need internal source, describe the behaviour in prose instead.
- Test for a line: it must not appear in the module's own source tree.
- Change log entries describe what changed for users and integrators only: [Add a Change Log Entry](../skills/add-changelog-entry/SKILL.md).
