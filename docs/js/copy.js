/* The buttons that copy a text of the page. data-copy holds the id of the element
   with the text, or several ids, whose texts are joined under the path of each file. */
(function () {
  "use strict";

  function textOf(sources) {
    if (sources.length === 1) return sources[0].textContent;
    return sources.map(function (source) {
      return "===== " + source.dataset.path + " =====\n\n" + source.textContent;
    }).join("\n\n");
  }

  // Without permission for the clipboard, the text is selected so that the person can copy it.
  function select(sources) {
    if (sources.length > 1) return "Copy the files one by one";
    getSelection().selectAllChildren(sources[0]);
    return "Selected. Press Ctrl+C";
  }

  document.querySelectorAll("[data-copy]").forEach(function (button) {
    var sources = button.dataset.copy.split(" ").map(function (id) { return document.getElementById(id); });
    var label = button.textContent;

    button.setAttribute("aria-live", "polite");
    button.addEventListener("click", function () {
      Promise.resolve()
        .then(function () { return navigator.clipboard.writeText(textOf(sources)); })
        .then(function () { return "Copied"; }, function () { return select(sources); })
        .then(function (message) {
          button.textContent = message;
          setTimeout(function () { button.textContent = label; }, 3000);
        });
    });
  });
})();
