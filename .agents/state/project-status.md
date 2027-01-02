---
name: Project Status
description: Current state of the documentation site repository, including documented orgs, build and test health, and hosting, as last verified.
tags:
  - agents/state
updated: 2027-01-02
---

# Project Status

> [!abstract] Snapshot
> The site documents fourteen org sections from one `docs/` tree with a shared theme. It has no build step, no tests, no CI workflow and no git tags.

## Implemented Capabilities

- Hub, important notices and fourteen org sections: complete, see [[org-sections]]
- Shared Silver Glass theme, runtime header and footer, versioned change logs: complete, see [[site-layout]]
- MCIdentity profession page generator: complete, see [[profession-generator]]
- Skill pages copied from the plugin repositories: complete, see [Copy the Skills](../skills/copy-the-skills/SKILL.md)
- Redirect stubs at every former address: complete, see [[site-layout]]
- License page at `/license/`, and one page with the text for every plugin: complete, see [[site-layout]]

## Build and Test Health

| Check | Command | Last Result | Verified |
|-------|---------|-------------|----------|
| Local preview | `python3 -m http.server 8000 --directory docs` | pages load, no console error | 2026-12-26 |
| Links | `python3 scripts/check_links.py` | 0 problems | 2027-01-02 |

## Versions and Environment

- Served by GitHub Pages from `docs/`; no environment variables: see `wiki/environment.md`.

## Last Change

- [[2027-01-02-batch-releases|Batch Releases]]
- [[2026-12-28-log-releases|Log Releases]]
- [[2026-12-28-command-visibility-releases|Command Visibility Releases]]
- [[2026-12-27-server-type-releases|Server Type Releases]]
- [[2026-12-27-analytics-releases|Analytics Releases]]
- [[2026-12-26-data-integrity-releases|Data Integrity Releases]]
