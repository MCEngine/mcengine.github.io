# API

This repository has no server API. Its "API" is the contract of the shared,
portable front-end system described in `DESIGN.md` — the runtime include system
and the shared theme assets. Pages and other repositories integrate against
these.

## Runtime include contract

Each page sets these globals in `<head>` before `js/site.js` runs:

```html
<script>
  window.SITE_ROOT = "../../";              // relative path back to docs/
  window.PAGE_SCOPE = "mcoriax/mcidentity"; // which partials/{scope}/ to load
  window.PAGE_SECTION = "commands";         // section id for active-nav highlighting
</script>
```

| Global | Type | Purpose |
|---|---|---|
| `window.SITE_ROOT` | string | Relative path from the page to `docs/` (`""`, `"../"`, `"../../"`, ...). |
| `window.PAGE_SCOPE` | string | An org (`mcoriax`) or org plugin (`mcoriax/mcidentity`) folder. The loader reads `partials/{scope}/`; hub and site wide pages leave it out and get `partials/`. |
| `window.PAGE_SECTION` | string | Matches a `data-section` value in the header so the active link is highlighted. |

Mount points the loader fills:

```html
<div id="site-header"></div>
<div id="site-footer"></div>
<aside class="logs-nav" id="logs-nav"></aside>  <!-- log pages that share a version list -->
```

`js/site.js` fetches `header.html`, `footer.html` and, where the mount exists,
`logs-nav.html` from the scope's partials. In a partial, `{{ROOT}}` becomes the path to
the scope folder and `{{SITE}}` the path to `docs/`. It then highlights the active link,
wires the mobile menu, builds the log product picker, injects a favicon and stamps the
footer year.

In `logs-nav.html`, each product is an `<h4>` followed by its `<ul>` of versions. A list
with `data-logs="{{SITE}}..."` names that product's log folder; the first list belongs
to the scope's own `logs/`.

## Root depth reference

| Page | `SITE_ROOT` |
|---|---|
| `docs/index.html` | `""` |
| `docs/{org}/index.html` | `"../"` |
| `docs/{org}/{plugin}/index.html` | `"../../"` |
| `docs/{org}/{plugin}/skill/{skill-id}/index.html` | `"../../../../"` |
| `docs/{org}/{plugin}/extension/{extension-id}/index.html` | `"../../../../"` |
| `docs/{org}/{plugin}/logs/{maj}/{min}/{patch}/index.html` | `"../../../../../../"` |

## Shared theme assets (imported by other sites)

Legacy shared assets remain available at stable URLs for the sites that have not
moved here yet (mcvalac, mcshot, mchaagenti):

* `https://mcengine.github.io/styles/main/style.css`
* `https://mcengine.github.io/styles/important/main.css`
* `https://mcengine.github.io/scripts/main/script.js`
