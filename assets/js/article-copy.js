/* Clipboard actions on article pages.
   - Code blocks and tables get a floating copy button. Code copies its
     text; tables copy tab-separated text (pastes into a spreadsheet) plus
     HTML (pastes into a document as a table). Tables are wrapped so a wide
     one scrolls inside its own box on small screens.
   - The share row's "Copy link" button.
   Without the Clipboard API the buttons are simply not shown. */
(function () {
  if (!navigator.clipboard) return;

  var ICON_COPY =
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="9" y="9" width="11" height="11" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M5 15V6a2 2 0 0 1 2-2h9" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>';
  var ICON_DONE =
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';

  function makeButton(label, getPayload) {
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "copy-btn";
    btn.setAttribute("aria-label", label);
    btn.title = label;
    btn.innerHTML = ICON_COPY;
    var timer;
    btn.addEventListener("click", function () {
      write(getPayload()).then(function () {
        btn.classList.add("is-done");
        btn.innerHTML = ICON_DONE + '<span class="copy-btn__text">Copied</span>';
        clearTimeout(timer);
        timer = setTimeout(function () {
          btn.classList.remove("is-done");
          btn.innerHTML = ICON_COPY;
        }, 1600);
      });
    });
    return btn;
  }

  function write(payload) {
    if (payload.html && window.ClipboardItem) {
      return navigator.clipboard
        .write([
          new ClipboardItem({
            "text/plain": new Blob([payload.text], { type: "text/plain" }),
            "text/html": new Blob([payload.html], { type: "text/html" }),
          }),
        ])
        .catch(function () { return navigator.clipboard.writeText(payload.text); });
    }
    return navigator.clipboard.writeText(payload.text);
  }

  function cellText(cell) {
    return cell.innerText.replace(/\s+/g, " ").trim();
  }

  // Share row: reveal "Copy link" and give it the same copied feedback.
  var share = document.querySelector("[data-share-copy]");
  if (share) {
    var shareIcon = share.innerHTML;
    var shareTimer;
    share.hidden = false;
    share.addEventListener("click", function () {
      navigator.clipboard.writeText(share.getAttribute("data-share-copy")).then(function () {
        share.classList.add("is-done");
        share.innerHTML = ICON_DONE;
        share.setAttribute("aria-label", "Link copied");
        share.title = "Link copied";
        clearTimeout(shareTimer);
        shareTimer = setTimeout(function () {
          share.classList.remove("is-done");
          share.innerHTML = shareIcon;
          share.setAttribute("aria-label", "Copy link");
          share.title = "Copy link";
        }, 1600);
      });
    });
  }

  var article = document.querySelector(".page__content:not(.manual__content)");
  if (!article) return;

  // Code blocks: the wrapper is already position: relative in the theme.
  article.querySelectorAll("div.highlighter-rouge, figure.highlight").forEach(function (block) {
    var code = block.querySelector("pre code") || block.querySelector("pre");
    if (!code) return;
    block.appendChild(
      makeButton("Copy code", function () {
        return { text: code.textContent.replace(/\n$/, "") };
      })
    );
  });

  // Tables: frame > scroller > table, with the button on the frame so it
  // stays put while a wide table scrolls.
  article.querySelectorAll("table").forEach(function (table) {
    if (table.closest(".highlight")) return; // rouge line-number tables
    var frame = document.createElement("div");
    frame.className = "table-frame";
    var scroller = document.createElement("div");
    scroller.className = "table-scroll";
    table.parentNode.insertBefore(frame, table);
    scroller.appendChild(table);
    frame.appendChild(scroller);
    frame.appendChild(
      makeButton("Copy table", function () {
        var tsv = Array.prototype.map
          .call(table.rows, function (row) {
            return Array.prototype.map.call(row.cells, cellText).join("\t");
          })
          .join("\n");
        return { text: tsv, html: table.outerHTML };
      })
    );
  });
})();
