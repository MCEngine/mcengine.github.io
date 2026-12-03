# Website structure — mcengine.github.io

This repository's own site structure and how-to guides. It is the one docs site for
every MCEngine family org; the old per-org sites only redirect here.

## URL layout

`docs/` is served by GitHub Pages, so `docs/x/index.html` is `/x/`. Every folder has
its own `index.html`.

| Path | Page |
|---|---|
| `/` | Hub: one card per org |
| `/important/` | Site wide notices |
| `/{org}/` | Org page: its main plugins and extensions |
| `/{org}/{plugin}/**` | A main plugin, such as `/mcoriax/mcidentity/` or `/mcengine/gradle-plugin/` |
| `/{org}/{plugin}/{module}/` | One page per module the plugin has: `api`, `common`, `bukkit`, `tools` |
| `/{org}/{plugin}/logs/` and `logs/{major}/{minor}/{patch}/` | Change log: latest, and one permalink per version |
| `/{org}/extension/` | The extensions of the org's main plugin |
| `/{org}/extension/{plugin}/**` | An extension (a plugin that needs a main plugin), such as `/mcoriax/extension/mcidentity-skill/`; same subpages as a main plugin |

A plugin name is its repository name (`mcidentity-skill`, `mcmarket`). Old paths
(`/github/`, `/gitlab/`) keep redirect stubs.

## Files

```
docs/
├── index.html                    hub
├── important/index.html
├── css/
│   ├── shared/                   the one theme: main.css (tokens), layout.css, components.css
│   ├── home/ logs/ repo/         shared section styles any org may use
│   └── {org}/{folder}/*.css      styles only one org's pages use (mcoriax/skill/skill.css,
│                                 mcpaimon/shared/theme.css, ...)
├── js/site.js                    runtime include loader
├── partials/
│   ├── header.html footer.html   hub and site wide pages
│   └── {scope}/                  header.html, footer.html, and logs-nav.html where a family
│                                 shares one version list; scope is an org or org/plugin
├── {org}/...                     pages, as in the URL layout
├── styles/ scripts/              legacy single-file theme, still imported by mcvalac,
│                                 mcshot and mchaagenti; do not move
scripts/{org}/                    page generators, such as scripts/mcoriax/generate_professions.py
```

## Page head

```html
<script>
  window.SITE_ROOT = "../../";            // back to docs/
  window.PAGE_SCOPE = "mcoriax/mcidentity"; // partials/{scope}/ to load; omit on hub pages
  window.PAGE_SECTION = "commands";        // data-section to highlight
</script>
<link rel="stylesheet" href="../../css/shared/main.css">
<link rel="stylesheet" href="../../css/shared/layout.css">
<link rel="stylesheet" href="../../css/shared/components.css">
<link rel="stylesheet" href="../../css/{section or org}/....css">
<script src="../../js/site.js" defer></script>
```

`<div id="site-header"></div>` opens `<body>` and `<div id="site-footer"></div>` closes
it. In a partial, `{{ROOT}}` is the scope folder and `{{SITE}}` is `docs/`. An extension
uses its main plugin's scope, so it shares that plugin's header.

## How to add content

### A plugin

1. Main plugin: `docs/{org}/{plugin}/index.html`. Extension:
   `docs/{org}/extension/{plugin}/index.html`, and a card on `docs/{org}/extension/`.
2. Add a card on `docs/{org}/index.html`; a new org also gets a card on `docs/index.html`,
   a link in `partials/header.html`, and `partials/{org}/header.html` and `footer.html`.
3. One page per module the plugin has, at `{plugin}/{module}/`: what it holds, and for a
   published module its coordinates and Gradle `compileOnly` block. List them in a
   Modules section on the plugin page.
4. Update [`INDEX.md`](../../INDEX.md).

Pages document usage only (see [`../rules/repository.md`](../rules/repository.md)).

### A change log entry for version X.Y.Z

1. Create `{plugin}/logs/X/Y/Z/index.html`, copying the newest version page.
2. Make `{plugin}/logs/index.html` mirror it.
3. Update the version list: inline on the page for a single plugin, or the one
   `partials/{scope}/logs-nav.html` for a family that shares a picker (MCIdentity,
   MCAgents). In that partial the newest entry links the log index and names its own
   page in `data-permalink`; an extension's list names its log folder in `data-logs`.
4. Describe what changed for users and integrators only.

### When a plugin changes

Update its pages here in the same piece of work: version chips and coordinates, the
module pages, and a change log entry.

## Verifying changes

```bash
python3 -m http.server 8000 --directory docs
# then open http://localhost:8000/
```

Click through the affected pages: the header and footer load, links resolve, and the
console shows no errors. Always test over HTTP, never `file://`.
