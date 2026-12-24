"""Checks every link of the site and the depth each page declares.

Run: python scripts/check_links.py

Prints each link to a page, file or anchor that does not exist, each link that goes through a redirect
page, and each page with a wrong SITE_ROOT. Exits with 1 when something is wrong.
"""
import posixpath
import re
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / "docs"
LINK = re.compile(r'(?:href|src|data-logs|data-permalink)="([^"]+)"')
REDIRECT = 'http-equiv="refresh"'


def resolve(page, link):
    """Returns the file a link opens, as a path below docs/, and its anchor."""
    folder = posixpath.dirname(page)
    if page.startswith("partials/"):
        scope = folder.removeprefix("partials").strip("/")
        link = link.replace("{{ROOT}}", f"/{scope}/" if scope else "/").replace("{{SITE}}", "/")
    path, _, anchor = link.partition("#")
    if not path:
        return page, anchor
    target = posixpath.normpath(posixpath.join("/" + folder, path)).strip("/")
    if not (DOCS / target).is_file():
        target = posixpath.join(target, "index.html")
    return target, anchor


def problems(page, pages):
    """Yields what is wrong on one page."""
    text = pages[page]
    for link in LINK.findall(text):
        if re.match(r"(https?|data|mailto):", link):
            continue
        target, anchor = resolve(page, link)
        if not (DOCS / target).is_file():
            yield f"{link} leads nowhere"
        elif anchor and target in pages and f'id="{anchor}"' not in pages[target]:
            yield f"{link} has no such anchor"
        elif REDIRECT in pages.get(target, ""):
            yield f"{link} goes through a redirect page"
    root = re.search(r'SITE_ROOT = "([^"]*)"', text)
    if root and root.group(1) != "../" * page.count("/"):
        yield f'SITE_ROOT is "{root.group(1)}"'


def main():
    pages = {p.relative_to(DOCS).as_posix(): p.read_text(encoding="utf-8") for p in DOCS.rglob("*.html")}
    found = [f"{page}: {problem}" for page in sorted(pages) for problem in problems(page, pages)]
    print("\n".join(found + [f"{len(pages)} files, {len(found)} problems"]))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
