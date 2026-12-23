# Requirements

## Purpose

`mcengine.github.io` is the one static documentation website for every MCEngine
family org, served by GitHub Pages from `docs/`. It documents MCEngine's own tooling
(the Gradle plugin, the `github` and `gitlab` libraries) and the plugins of MCOriax,
MCClauneck, MCPaimon, MCBelith, MCRealm and MCMultiverse.

## Functional

* A hub (`docs/index.html`) with a card per org.
* Per org: `docs/{org}/index.html`, main plugins under `docs/{org}/{plugin}/`, and
  extensions under `docs/{org}/extension/{plugin}/` with an index at
  `docs/{org}/extension/`. An extension's folder is its plugin name without the main
  plugin's name, such as `skills` for MCIdentitySkills.
* Links end in a slash and never name `index.html`.
* Per plugin: a page per module it has (`api`, `common`, `bukkit`, `tools`).
* A change log per plugin:
  * `{plugin}/logs/index.html` — always mirrors the latest release.
  * `{plugin}/logs/{major}/{minor}/{patch}/index.html` — a permanent page per released
    version (Semantic Versioning).
* Shared header and footer injected at runtime so navigation lives in one place.
* Pages that moved keep a redirect stub at their old path.

## Non functional

* **Self-contained.** No external fonts, scripts, stylesheets, CDNs, or runtime
  network calls. Everything ships in-repo.
* **Static only.** Plain HTML, CSS, and JavaScript; no build step.
* **Design system.** Follow `DESIGN.md` (Silver Glass): token-driven, layered
  CSS, accessible, responsive down to ~360px.
* **Content boundary.** Pages document *usage* of a module's public class only;
  they never expose internal implementation source (see `AGENTS.md`).
* **Backwards compatibility.** The shared assets under `docs/styles/` and
  `docs/scripts/` are imported by external sites and must not break. Moved pages
  keep a redirect at their old URL.

## Versioning

* Newly created project starts at `0.0.0`. Every pull request updates the version
  using `Major.Minor.Patch`. Module log directories mirror the released version.
