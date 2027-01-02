"""The plugins of the site and the page that the generators write for them."""
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / "docs"

# Repository folder: the name people know, and the folder of the plugin on the site.
PLUGINS = {
    "actions": ("MCEngine actions", "mcengine/actions"),
    "gradle-plugin": ("build-logic Gradle plugin", "mcengine/gradle-plugin"),
    "mclibs": ("MCLibs", "mcengine/mclibs"),
    "server-axum": ("the central server", "mcengine/server-axum"),
    "mcidentity": ("MCIdentity", "mcoriax/mcidentity"),
    "mcidentity-skills": ("MCIdentitySkills", "mcoriax/mcidentity-skills"),
    "mcidentity-rune": ("MCIdentityRune", "mcoriax/mcidentity-rune"),
    "mcidentity-cosmetic": ("MCIdentityCosmetic", "mcoriax/mcidentity-cosmetic"),
    "mcidentity-profession-examples": (
        "MCIdentityProfessionExamples", "mcoriax/mcidentity-professions/extension/mcidentity-profession-examples"),
    "mcidentity-professions": ("MCIdentityProfessions", "mcoriax/mcidentity-professions"),
    "mcidentity-sigils": ("MCIdentitySigils", "mcoriax/mcidentity-sigils"),
    "mceconomy": ("MCEconomy", "mcclauneck/mceconomy"),
    "mceconomy-market": ("MCEconomyMarket", "mcclauneck/mceconomy-market"),
    "mceconomy-slayer-rewards": ("MCEconomySlayerRewards", "mcclauneck/mceconomy-slayer-rewards"),
    "mcagents": ("MCAgents", "mcpaimon/mcagents"),
    "mcagents-chat": ("MCAgentsChat", "mcpaimon/mcagents-chat"),
    "mcpass": ("MCPass", "mcbelith/mcpass"),
    "mcachievement": ("MCAchievement", "mcbelial/mcachievement"),
    "mcstory": ("MCStory", "mcipos/mcstory"),
    "mcmembership": ("MCMembership", "mcnaberius/mcmembership"),
    "mcpackage": ("MCPackage", "mcseere/mcpackage"),
    "mcbackpack": ("MCBackpack", "mcvalac/mcbackpack"),
    "mclog": ("MCLog", "mcvassago/mclog"),
    "mcrealm": ("MCRealm", "mcrealm/mcrealm"),
    "mcparty": ("MCParty", "mcbarbatos/mcparty"),
    "mcquest": ("MCQuest", "mcforas/mcquest"),
    "mcmultiverse": ("MCMultiverse", "mcmultiverse/mcmultiverse"),
}

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — MCEngine docs</title>
  <meta name="description" content="{summary}">
  <script>
    window.SITE_ROOT = "{root}";
    window.PAGE_SCOPE = "{scope}";
    window.PAGE_SECTION = "{section}";
  </script>
  <link rel="stylesheet" href="{root}css/shared/main.css">
  <link rel="stylesheet" href="{root}css/shared/layout.css">
  <link rel="stylesheet" href="{root}css/shared/components.css">
  <link rel="stylesheet" href="{root}css/skill/skill.css">
  <script src="{root}js/site.js" defer></script>{script}
</head>
<body>
  <div id="site-header"></div>

  <main class="container narrow">
    <nav class="breadcrumbs" aria-label="Breadcrumb">
{crumbs}
    </nav>
{content}
  </main>

  <div id="site-footer"></div>
</body>
</html>
"""


def crumbs(*steps):
    """Breadcrumbs from (address, text) pairs; the last step is this page and has no address."""
    parts = [f'      <a href="{address}">{text}</a>' if address else f'      <span aria-current="page">{text}</span>'
             for address, text in steps]
    return '\n      <span class="sep" aria-hidden="true">/</span>\n'.join(parts)


def write(folder, home, section, **values):
    """Writes the page of a folder below a plugin, whose own page is home."""
    root = "../" * len(folder.relative_to(DOCS).parts)
    scope = re.search(r'PAGE_SCOPE = "([^"]*)"', home).group(1)
    folder.mkdir(parents=True)
    (folder / "index.html").write_text(
        PAGE.format(root=root, scope=scope, section=section, **values), encoding="utf-8", newline="\n")
