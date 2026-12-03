# Repository-specific rules — mcengine.github.io

This repository is the **static documentation website** for every MCEngine family
org, published with GitHub Pages from the [`docs/`](docs/) folder. Each org has a section
under `/{org}/`: main plugins at `/{org}/{plugin}/`, extensions at
`/{org}/extension/{plugin}/`. The old org sites (mcoriax, mcbelith, mcpaimon, mcclauneck,
mcrealm and mcmultiverse `.github.io`) only redirect here. Read [`INDEX.md`](INDEX.md) for
the file structure, [`DESIGN.md`](DESIGN.md) for the design system and
[`architecture/website.md`](../architecture/website.md) for the layout.

---

## Iron Rules

### 1. Never expose internal source code

This is a **public, user-facing** documentation site. It documents how to *use*
a module, never how it is built inside.

* **Do not** copy a module's implementation (Java classes, method bodies,
  internal fields, private helpers, package-internal utilities such as the HTTP
  client, JSON reader, or resolver) onto any page.
* For each library or plugin, show **only its public contract**: how a consumer
  depends on it and calls it (for example `GitHubPlatform`, `MCIdentityProvider`),
  the public method signatures, parameters and return types, commands,
  configuration and build settings. Nothing about how those are implemented.
* Code blocks are allowed only when they are **consumer-facing**:
  * calling the public API (`platform.getLatestTag()`, `platform.CompareVersion("1.0.0")`, …),
  * build configuration (`build.gradle`, dependency + repository declarations),
  * the coordinates needed to depend on the artifact.
* If an example seems to require internal source to explain something, describe
  the behaviour in prose instead and link to the public API surface.

When in doubt, ask: *"Would this line appear in the module's own source tree?"*
If yes, it does not belong on the site.

### 2. Keep the site self-contained

No external fonts, scripts, stylesheets, CDNs, trackers, or network calls at
runtime. Everything ships in-repo. Inline small SVGs / data URIs when an asset
is needed. This keeps the site fast, private, and CSP-friendly.

Never create a `.nojekyll` file. GitHub Pages serves the static files without
one.

### 3. Follow the existing conventions

* Every page injects the shared header/footer via the client-side loader
  (`docs/js/site.js` + `docs/partials/`). Do not hard-code the nav into a page.
* CSS lives under `docs/css/`. The one theme is `docs/css/shared/` (`main.css`
  tokens, `layout.css`, `components.css`). Styles any org may use go in
  `docs/css/{folder}/`; styles only one org's pages use go in
  `docs/css/{org}/{folder}/`.
* Use the design tokens and components from [`DESIGN.md`](DESIGN.md); do not
  invent new colors or one-off styles.
* Keep files focused (one page = one folder). Prefer editing shared partials
  over duplicating markup.
* The legacy single-file theme under `docs/styles/` and `docs/scripts/` is still
  imported by URL by mcvalac, mcshot and mchaagenti `.github.io`. Leave it in place
  until those sites move here.
* When a plugin is updated, update its pages here in the same piece of work.

---
