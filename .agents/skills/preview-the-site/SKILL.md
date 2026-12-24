---
name: preview-the-site
description: Serves docs/ locally over HTTP and checks the affected pages. Use before committing any change under docs/.
metadata:
  tags: agents/skill area/site
  related: "page-template"
  updated: "2026-12-24"
---

# Preview the Site

Outcome: the affected pages load their header and footer, links resolve and the console shows no errors.

## When to Use

- Before committing a change under `docs/`.

## Prerequisites

- `python3` available. The site has no build step and needs no environment variables.

## Steps

1. Serve `docs/` over HTTP. Never open pages as `file://`, because the header and footer are fetched at runtime.
   ```bash
   python3 -m http.server 8000 --directory docs
   ```
2. Open `http://localhost:8000/` and click through the affected pages.
3. Check every link and page depth.
   ```bash
   python3 scripts/check_links.py
   ```

## Verification

- `check_links.py` reports 0 problems. The header and footer load, every link resolves and the browser console shows no errors.

## Related

- [[page-template|Page Template]]
