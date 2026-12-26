"""Copies the skills of the plugin repositories into the site.

Run: python scripts/skills/copy_skills.py FOLDER

FOLDER holds the repositories, such as FOLDER/mceconomy. A skill is the folder skills/{skill-id}/ of a
repository with its SKILL.md and, for a large skill, more .md files. Each repository gets one list at
{plugin}/skills/ and one page for each skill at {plugin}/skill/{skill-id}/, in the folder PLUGINS names.
A repository that is not in FOLDER keeps its pages. In a repository that is there, every page is written
again and the page of a skill that is gone is removed. Don't edit these pages by hand.
"""
import html
import re
import shutil
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parents[2] / "docs"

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
        "MCIdentityProfessionExamples", "mcoriax/mcidentity/extension/mcidentity-profession-examples"),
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

LIST = """    <section class="hero">
      <span class="eyebrow">Skills · {plugin}</span>
      <h1>Skills of {plugin}</h1>
      <p class="lead">Each skill is one guide for one job with {plugin}. Choose one, copy it into your own project, and let your AI follow it. It needs no other page.</p>
    </section>

    <ul class="skills">
{items}
    </ul>"""

ITEM = """      <li>
        <h2><a href="../skill/{id}/">{title}</a></h2>
        <p>{summary}</p>
      </li>"""

SKILL = """    <section class="hero">
      <span class="eyebrow">Skill · {plugin}</span>
      <h1>{title}</h1>
      <p class="lead">{summary}</p>{files}
    </section>

{blocks}

    <div class="btn-row">
      <a class="btn" href="../../skills/">All skills of {plugin}</a>
      <a class="btn" href="../../">About {plugin}</a>
    </div>"""

FILES = """
      <p>This skill has {count} files. Start with SKILL.md; it says when each of the others is needed.</p>
      <div class="chip-row">
{links}
      </div>
      <div class="btn-row">
        <button class="btn btn--primary" type="button" data-copy="{ids}">Copy all {count} files</button>
      </div>"""

BLOCK = """    <section class="skill-file" id="{id}">
      <div class="skill-bar">
        <p>Save it in your own project as <strong>{path}</strong></p>
        <button class="btn{primary}" type="button" data-copy="{id}-text">Copy {what}</button>
      </div>
      <div class="skill" id="{id}-text" data-path="{path}" role="region" aria-label="The text of {name}" tabindex="0">{text}</div>
    </section>"""


def field(text, name):
    return re.search(rf"^{name}: *(.+)$", text, re.M).group(1).strip("\"'")


def read(folder):
    """The id, the title, the description and every file of a skill, SKILL.md first."""
    texts = {path.relative_to(folder).as_posix(): path.read_text(encoding="utf-8").replace("\r\n", "\n")
             for path in sorted(folder.rglob("*.md"))}
    main = texts.pop("SKILL.md")
    return {
        "id": folder.name,
        "title": html.escape(re.search(r"^# (.+)$", main, re.M).group(1).replace("`", "")),
        "summary": html.escape(field(main, "description")),
        "files": {"SKILL.md": main, **texts},
    }


def block_id(name):
    return "file-" + re.sub(r"[^a-z0-9]+", "-", name.lower().removesuffix(".md")).strip("-")


def skill_content(plugin, skill):
    files = skill["files"]
    alone = len(files) == 1
    # The text goes on the page exactly as it is in the file.
    blocks = "\n\n".join(BLOCK.format(
        id=block_id(name), name=html.escape(name), path=html.escape(f"skills/{skill['id']}/{name}"),
        primary=" btn--primary" if alone else "", what="the skill" if alone else html.escape(name),
        text=html.escape(text, quote=False)) for name, text in files.items())
    listing = "" if alone else FILES.format(
        count=len(files), ids=" ".join(block_id(name) + "-text" for name in files),
        links="\n".join(f'        <a class="chip" href="#{block_id(name)}">{html.escape(name)}</a>' for name in files))
    return SKILL.format(plugin=plugin, title=skill["title"], summary=skill["summary"], files=listing, blocks=blocks)


def crumbs(*steps):
    """Breadcrumbs from (address, text) pairs; the last step is this page and has no address."""
    parts = [f'      <a href="{address}">{text}</a>' if address else f'      <span aria-current="page">{text}</span>'
             for address, text in steps]
    return '\n      <span class="sep" aria-hidden="true">/</span>\n'.join(parts)


def write(folder, home, **values):
    root = "../" * len(folder.relative_to(DOCS).parts)
    scope = re.search(r'PAGE_SCOPE = "([^"]*)"', home).group(1)
    folder.mkdir(parents=True)
    (folder / "index.html").write_text(
        PAGE.format(root=root, scope=scope, section="skills", **values), encoding="utf-8", newline="\n")


def copy(repository, plugin, place):
    folder = DOCS / place
    home = (folder / "index.html").read_text(encoding="utf-8")
    skills = [read(path.parent) for path in sorted(repository.glob("skills/*/SKILL.md"))]
    for old in ("skills", "skill"):
        shutil.rmtree(folder / old, ignore_errors=True)
    for skill in skills:
        write(folder / "skill" / skill["id"], home, title=skill["title"], summary=skill["summary"],
              crumbs=crumbs(("../../", plugin), ("../../skills/", "Skills"), ("", skill["title"])),
              script=f'\n  <script src="{"../" * (len(Path(place).parts) + 2)}js/copy.js" defer></script>',
              content=skill_content(plugin, skill))
    write(folder / "skills", home, title=f"Skills of {plugin}",
          summary=f"Guides that let a developer and an AI work with {plugin}, one job each.",
          crumbs=crumbs(("../", plugin), ("", "Skills")), script="",
          content=LIST.format(plugin=plugin, items="\n".join(ITEM.format(**skill) for skill in skills)))
    return len(skills)


def main(folder):
    found = [name for name in PLUGINS if (Path(folder) / name / "skills").is_dir()]
    if not found:
        sys.exit(f"{folder} has no plugin with skills")
    for name in found:
        plugin, place = PLUGINS[name]
        print(f"{name}: {copy(Path(folder) / name, plugin, place)} skills")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
