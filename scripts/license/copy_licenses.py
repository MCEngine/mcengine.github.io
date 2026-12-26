"""Copies the LICENSE of the plugin repositories into the site.

Run: python scripts/license/copy_licenses.py FOLDER

FOLDER holds the repositories, such as FOLDER/mceconomy. Each one gets a page at {plugin}/LICENSE/ with the
text of its file, in the folder PLUGINS names. A repository that is not in FOLDER keeps its page. Don't edit
these pages by hand.
"""
import html
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from plugin_pages import DOCS, PLUGINS, crumbs, write  # noqa: E402

CONTENT = """    <section class="hero">
      <span class="eyebrow">License · {plugin}</span>
      <h1>License of {plugin}</h1>
      <p class="lead">{summary}</p>
    </section>

{text}
    <div class="btn-row">
      <a class="btn" href="../">About {plugin}</a>
      <a class="btn" href="{site}license/">All licenses</a>
    </div>"""

TEXT = """    <div class="skill" role="region" aria-label="The license of {plugin}" tabindex="0">{license}</div>
"""

# The kind of a license, by words of its text, and what it means in one sentence.
KINDS = (
    ("Commercial License", "A commercial license. Use and change {plugin} inside your own organization, and do not pass it on."),
    ("Open Core License", "An open core license. Use, change and sell what you build, and say where the original comes from."),
    ("Permission is hereby granted, free of charge", "The MIT License. Use, change and sell it, and keep this text with every copy."),
)
NO_TERMS = "{plugin} has no license text yet. Until it has one, nobody but its owner may copy, change or share it."


def terms(repository):
    """The text of the LICENSE, or nothing when there is no file or only a heading in it."""
    file = repository / "LICENSE"
    text = file.read_text(encoding="utf-8").replace("\r\n", "\n").strip() if file.is_file() else ""
    return text if "\n" in text else ""


def summary(text):
    return next((meaning for words, meaning in KINDS if words in text), "The license of {plugin}.") if text else NO_TERMS


def copy(repository, plugin, place):
    folder = DOCS / place
    license_text = terms(repository)
    meaning = summary(license_text).format(plugin=plugin)
    shutil.rmtree(folder / "LICENSE", ignore_errors=True)
    write(folder / "LICENSE", (folder / "index.html").read_text(encoding="utf-8"), "license",
          title=f"License of {plugin}", summary=meaning, crumbs=crumbs(("../", plugin), ("", "License")), script="",
          content=CONTENT.format(
              plugin=plugin, summary=meaning, site="../" * (len(Path(place).parts) + 1),
              text=TEXT.format(plugin=plugin, license=html.escape(license_text, quote=False)) if license_text else ""))
    return meaning


def main(folder):
    found = [name for name in PLUGINS if (Path(folder) / name).is_dir()]
    if not found:
        sys.exit(f"{folder} has no plugin")
    for name in found:
        plugin, place = PLUGINS[name]
        print(f"{name}: {copy(Path(folder) / name, plugin, place)}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
