# System

## Overview

A static, dependency-free documentation site. The visual language is the
**Silver Glass** design system (`DESIGN.md`); pages compose shared components and
inject a shared header/footer at runtime.

## Layers

```
DESIGN.md                        source of truth for the visual language
docs/
  css/
    shared/main.css              :root tokens + base element styles
    shared/layout.css            header, nav, footer, breadcrumbs, container
    shared/components.css        cards, accordions, tables, badges, buttons, callouts
    {folder}/*.css               section styles any org may use (home, repo, logs)
    {org}/{folder}/*.css         styles only one org's pages use
  js/site.js                     runtime include loader
  partials/header.html, footer.html          hub and site wide pages
  partials/{scope}/header.html, footer.html  per org or org/plugin; logs-nav.html for shared version lists
  index.html                     hub
  {org}/index.html               org page
  {org}/{plugin}/...             plugin pages, modules, skills and logs
  {org}/{plugin}/extension/...   extension pages, modules, skills and logs
```

A page links stylesheets in order: `shared/main.css` → `shared/layout.css` →
`shared/components.css` → section or org stylesheets.

## Runtime include flow

1. The page sets `window.SITE_ROOT`, `window.PAGE_SCOPE` and `window.PAGE_SECTION`,
   then loads `js/site.js`.
2. `site.js` fetches `partials/{scope}/header.html`, `footer.html` and, on a log page
   with the mount, `logs-nav.html`.
3. It replaces `{{ROOT}}` with the scope folder and `{{SITE}}` with `docs/`, injects the
   markup, highlights the active nav link, wires the mobile menu, builds the log
   product picker, injects a favicon, and stamps the footer year.

Because it uses `fetch()`, the site must be served over HTTP.

## Change-log model

Logs use a versioned directory structure so every build has a permanent URL:
`{plugin}/logs/{major}/{minor}/{patch}/index.html`. The plugin's
`logs/index.html` mirrors the latest version and links every version in a
side navigation, newest first, with a `Latest` pill on the newest.

## Legacy shared assets

`docs/styles/` and `docs/scripts/` predate the Silver Glass system and remain in
place because mcvalac, mcshot and mchaagenti `.github.io` import them by URL. Keep them working when
changing site structure.
