---
name: Page Template
description: The head, body skeleton, partial placeholders and stylesheet order every page of the documentation site uses.
tags:
  - agents/domain
  - area/architecture
related:
  - "[[site-layout]]"
  - "[[site-conventions]]"
  - "[[0002-runtime-included-header-and-footer]]"
source-paths:
  - docs/js/site.js
  - docs/partials/
  - docs/css/shared/
updated: 2026-12-24
---

# Page Template

Every page loads its header and footer at runtime through `docs/js/site.js`: [[0002-runtime-included-header-and-footer]].

## Page Head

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

## Rules and Invariants

- `<div id="site-header"></div>` opens `<body>` and `<div id="site-footer"></div>` closes it.
- Stylesheet order is `shared/main.css`, `shared/layout.css`, `shared/components.css`, then section or org styles.
- In a partial, `{{ROOT}}` is the scope folder and `{{SITE}}` is `docs/`.
- An extension uses the scope of its plugin, so it shares that plugin's header. The log pages of MCIdentity's and MCAgents' related plugins use that scope too, because they share one version list.
- Never hard-code the nav into a page. Use the tokens and components of `DESIGN.md`; do not add colors or one-off styles.
- Where a family shares one version list (MCIdentity, MCAgents), the list is `partials/{scope}/logs-nav.html`: [Add a Change Log Entry](../skills/add-changelog-entry/SKILL.md).
