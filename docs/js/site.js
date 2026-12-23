/* ==========================================================================
   Silver Glass — runtime include loader for every page of the site.

   Each page sets these globals in <head> before this script runs:
     window.SITE_ROOT     relative path back to docs/ ("", "../", ...)
     window.PAGE_SCOPE    the folder whose partials the page uses: an org
                          ("mcoriax") or an org plugin ("mcoriax/mcidentity");
                          empty for site wide pages such as the hub
     window.PAGE_SECTION  section id used to highlight the active nav link

   It loads partials/{scope}/header.html, footer.html and, on log pages,
   logs-nav.html (partials/header.html and footer.html when there is no scope).
   In a partial, {{ROOT}} becomes the path to the scope folder and {{SITE}} the
   path to docs/. It then wires the mobile menu, the active section, the log
   version navigation, the favicon and the footer year. Because it uses
   fetch(), serve the site over HTTP when testing. No external dependencies.
   ========================================================================== */
(function () {
  "use strict";

  var SITE = typeof window.SITE_ROOT === "string" ? window.SITE_ROOT : "";
  var SCOPE = window.PAGE_SCOPE || "";
  // Relative path from the current page to its scope folder.
  var ROOT = SCOPE ? SITE + SCOPE + "/" : SITE;
  var SECTION = window.PAGE_SECTION || "";
  var PARTIALS = SITE + "partials/" + (SCOPE ? SCOPE + "/" : "");

  function injectPartial(targetId, file, after) {
    var mount = document.getElementById(targetId);
    if (!mount) { if (after) after(); return; }
    fetch(PARTIALS + file)
      .then(function (r) { return r.ok ? r.text() : ""; })
      .then(function (html) {
        // Resolve org and site relative links inside the partial. On the hub both
        // are empty, and an empty link would point at the current page's query and hash.
        mount.innerHTML = html.replace(/\{\{ROOT\}\}/g, ROOT || "./").replace(/\{\{SITE\}\}/g, SITE || "./");
        if (after) after();
      })
      .catch(function () { if (after) after(); });
  }

  function stampYear() {
    var year = String(new Date().getFullYear());
    var nodes = document.querySelectorAll("#footer-year, [data-year]");
    for (var i = 0; i < nodes.length; i++) nodes[i].textContent = year;
  }

  function wireHeader() {
    // Active section highlight.
    if (SECTION) {
      var active = document.querySelectorAll('.site-header [data-section="' + SECTION + '"]');
      for (var i = 0; i < active.length; i++) active[i].classList.add("is-active");
    }
    // Mobile toggle.
    var toggle = document.querySelector(".nav__toggle");
    var links = document.getElementById("nav-links");
    if (toggle && links) {
      toggle.addEventListener("click", function () {
        var open = links.classList.toggle("is-open");
        toggle.setAttribute("aria-expanded", open ? "true" : "false");
      });
      links.addEventListener("click", function (e) {
        if (e.target.closest("a")) {
          links.classList.remove("is-open");
          toggle.setAttribute("aria-expanded", "false");
        }
      });
      // Collapse into the menu whenever the links do not fit on one row.
      var nav = links.closest(".nav");
      if (nav) {
        var fit = function () {
          nav.classList.remove("is-compact");
          if (nav.scrollWidth > nav.clientWidth + 1) nav.classList.add("is-compact");
        };
        fit();
        window.addEventListener("resize", fit);
        if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
      }
    }
  }

  // How many versions the log navigation shows before it starts scrolling.
  var VISIBLE_VERSIONS = 5;

  // How much of the row after them is left showing. Several platforms draw an
  // overlay scrollbar that stays invisible until you scroll, so a cut-off row is
  // what tells a reader there is more below — without it, five versions look
  // like all of them.
  var PEEK = 0.45;

  /**
   * Resolves a URL against the current page and drops a trailing "index.html",
   * so "/logs/skill/" and "/logs/skill/index.html" compare equal.
   */
  function pagePath(href) {
    return new URL(href, location.href).pathname.replace(/index\.html$/, "");
  }

  /**
   * The group whose log folder holds this page, or -1 when none does. The
   * deepest folder wins, so a product nested under another's logs/ is found.
   */
  function groupOf(groups, here) {
    var best = -1;
    for (var i = 0; i < groups.length; i++) {
      if (here.indexOf(groups[i].base) === 0
          && (best === -1 || groups[i].base.length > groups[best].base.length)) best = i;
    }
    return best;
  }

  /**
   * Reads the product groups out of the loaded partial.
   *
   * Each group is an <h4> naming a product followed by its <ul> of versions.
   * Pairing them here rather than listing products in this file keeps the
   * partial the only place a product is declared.
   */
  function readGroups(nav) {
    var lists = nav.getElementsByTagName("ul");
    var groups = [];
    for (var i = 0; i < lists.length; i++) {
      var heading = lists[i].previousElementSibling;
      if (!heading || heading.tagName !== "H4") continue;
      groups.push({
        heading: heading,
        list: lists[i],
        // data-logs names the product's log folder. The main plugin's list has
        // none: it lives at the scope's own logs/.
        base: pagePath(lists[i].getAttribute("data-logs") || ROOT + "logs/")
      });
    }
    return groups;
  }

  /**
   * Shows one product's versions at a time, chosen from a dropdown.
   *
   * Stacked, the four lists ran twenty rows down the page. The dropdown names
   * the product, which is why each group's own heading is hidden once it is
   * built — the partial's headings supply the option labels rather than being
   * shown twice.
   */
  function buildProductPicker(nav, groups, here) {
    // Built from elements rather than a <select>: a native select's option list
    // is drawn by the operating system and no stylesheet can reach it, so it
    // could never match the rest of the site. This mirrors the header's
    // Platforms dropdown, and carries the keyboard behaviour a select gave for
    // free — arrow keys, Enter, Escape, and focus returning to the toggle.
    var picker = document.createElement("div");
    picker.className = "logs-picker";

    var toggle = document.createElement("button");
    toggle.type = "button";
    toggle.className = "logs-picker__toggle";
    toggle.setAttribute("aria-haspopup", "listbox");
    toggle.setAttribute("aria-expanded", "false");

    var menu = document.createElement("ul");
    menu.className = "logs-picker__menu";
    menu.setAttribute("role", "listbox");
    menu.setAttribute("aria-label", "Choose a product");
    menu.hidden = true;

    var options = [];
    for (var i = 0; i < groups.length; i++) {
      var option = document.createElement("li");
      option.className = "logs-picker__option";
      option.setAttribute("role", "option");
      option.setAttribute("tabindex", "-1");
      option.textContent = groups[i].heading.textContent.trim();
      menu.appendChild(option);
      options.push(option);
    }

    var selected = 0;

    function show(index) {
      selected = index;
      toggle.textContent = options[index].textContent;
      for (var j = 0; j < groups.length; j++) {
        groups[j].heading.hidden = true;
        groups[j].list.hidden = j !== index;
        options[j].setAttribute("aria-selected", j === index ? "true" : "false");
      }
      // Both need the list on screen: a hidden element measures zero.
      limitHeight(groups[index].list);
      revealCurrent(groups[index].list);
    }

    function setOpen(open, focusIndex) {
      menu.hidden = !open;
      picker.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      if (open) options[typeof focusIndex === "number" ? focusIndex : selected].focus();
    }

    function choose(index) {
      show(index);
      setOpen(false);
      toggle.focus();
    }

    toggle.addEventListener("click", function () { setOpen(menu.hidden); });
    toggle.addEventListener("keydown", function (e) {
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        setOpen(true, e.key === "ArrowDown" ? 0 : options.length - 1);
      }
    });

    menu.addEventListener("click", function (e) {
      var index = options.indexOf(e.target);
      if (index !== -1) choose(index);
    });
    menu.addEventListener("keydown", function (e) {
      var at = options.indexOf(document.activeElement);
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        var step = e.key === "ArrowDown" ? 1 : -1;
        options[(at + step + options.length) % options.length].focus();
      } else if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        if (at !== -1) choose(at);
      } else if (e.key === "Escape" || e.key === "Tab") {
        setOpen(false);
        if (e.key === "Escape") toggle.focus();
      }
    });

    // Anywhere outside closes it, the way every other menu on the web behaves.
    document.addEventListener("click", function (e) {
      if (!menu.hidden && !picker.contains(e.target)) setOpen(false);
    });

    picker.appendChild(toggle);
    picker.appendChild(menu);
    nav.insertBefore(picker, nav.firstChild);

    // Open on the product being read rather than on the first in the list.
    var start = Math.max(groupOf(groups, here), 0);
    show(start);
  }

  /**
   * Caps a long list at VISIBLE_VERSIONS rows and lets it scroll.
   *
   * The height is measured from where the last visible row actually sits rather
   * than calculated from row heights and gaps. Spacing here comes from three
   * stylesheets at once — including a global li margin that grid does not
   * collapse — so measuring is the only way to stay right when one changes.
   *
   * @param list A list that is currently on screen.
   */
  function limitHeight(list) {
    if (list.children.length <= VISIBLE_VERSIONS || list.style.maxHeight) return;
    // Cut through the row after the last visible one rather than adding a gap
    // to the row before it: the space between rows is margin plus grid gap, so
    // measuring from the next row itself is what makes the cut land on it.
    var next = list.children[VISIBLE_VERSIONS].getBoundingClientRect();
    var cut = next.top + next.height * PEEK;
    list.style.maxHeight = (cut - list.getBoundingClientRect().top) + "px";
    list.classList.add("is-scrollable");
  }

  /**
   * Scrolls a list so the entry for the page being read is visible.
   *
   * Scrolls the list itself rather than calling scrollIntoView, which would be
   * free to scroll the whole window and jump the reader away from the top of
   * the page they just opened.
   *
   * Moves by the smallest amount that brings the entry into view, and not at
   * all when it is already there. Pinning it to the top instead would push the
   * newer releases above it out of sight, which is the context a reader looking
   * at an old version most wants.
   */
  function revealCurrent(list) {
    if (!list.classList.contains("is-scrollable")) return;
    var current = list.querySelector("a.is-current");
    if (!current) return;

    var view = list.getBoundingClientRect();
    var entry = current.getBoundingClientRect();
    if (entry.top < view.top) {
      list.scrollTop -= view.top - entry.top;
    } else if (entry.bottom > view.bottom) {
      list.scrollTop += entry.bottom - view.bottom;
    }
  }

  /**
   * Marks the entry pointing at this page, and appends the "back" link.
   *
   * Both are per-page, which is exactly why they are computed here instead of
   * being written into the partial — the partial stays one shared list of
   * versions with nothing page-specific in it.
   */
  function wireLogsNav() {
    var nav = document.getElementById("logs-nav");
    if (!nav) return;

    var here = pagePath(location.pathname);

    var links = nav.getElementsByTagName("a");
    for (var i = 0; i < links.length; i++) {
      // The newest entry stands for two URLs: the index that mirrors it, and
      // its own permalink. Either one means the reader is on that release.
      var permalink = links[i].getAttribute("data-permalink");
      if (pagePath(links[i].getAttribute("href")) === here
          || (permalink && pagePath(permalink) === here)) {
        links[i].classList.add("is-current");
      }
    }

    var groups = readGroups(nav);
    if (groups.length > 1) buildProductPicker(nav, groups, here);

    // Where "back" goes depends on which product's log folder holds this page.
    var at = groupOf(groups, here);
    if (at === -1) return;
    if (at === 0 && here === groups[0].base) return; // Already the top of the tree.

    var back = document.createElement("p");
    back.className = "logs-nav__back";
    var link = document.createElement("a");
    if (here === groups[at].base) {
      // A product's own index: the only way out is up to the main plugin's logs.
      link.href = groups[0].base;
      link.textContent = "← " + groups[0].heading.textContent.trim() + " logs";
    } else {
      link.href = groups[at].base;
      link.textContent = "← Back to latest";
    }
    back.appendChild(link);
    nav.appendChild(back);
  }

  function ensureFavicon() {
    if (document.querySelector('link[rel="icon"]')) return;
    var svg =
      '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">' +
      '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">' +
      '<stop offset="0" stop-color="#b9c2d0"/>' +
      '<stop offset="1" stop-color="#5b7189"/></linearGradient></defs>' +
      '<rect x="3" y="3" width="26" height="26" rx="7" fill="url(#g)"/></svg>';
    var link = document.createElement("link");
    link.rel = "icon";
    link.type = "image/svg+xml";
    link.href = "data:image/svg+xml," + encodeURIComponent(svg);
    document.head.appendChild(link);
  }

  /** Shows /mcoriax/ in the address bar when the page was opened as /mcoriax/index.html. */
  function hideIndexFile() {
    if (!/\/index\.html$/.test(location.pathname)) return;
    history.replaceState(null, "", pagePath(location.pathname) + location.search + location.hash);
  }

  function start() {
    hideIndexFile();
    ensureFavicon();
    injectPartial("site-header", "header.html", wireHeader);
    injectPartial("site-footer", "footer.html", stampYear);
    // Only log pages that share one version list carry this mount.
    injectPartial("logs-nav", "logs-nav.html", wireLogsNav);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
