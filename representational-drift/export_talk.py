"""
Pack the built talk (the talk/ folder) into ONE html file that works without internet:
every video, picture and script goes inside the page.

    python3 export_talk.py [saved_layout.json]

With a layout file (the edits saved in the hosted page), those titles and positions become
the page's built-in ones. Output: export/drift_talk_offline.html
"""
import base64, json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
TALK = HERE / "talk"
MIME = {".mp4": "video/mp4", ".png": "image/png", ".jpg": "image/jpeg", ".webp": "image/webp"}

LOADER = """<script>
(function () {
  // turn the files kept inside this page into addresses the browser can play
  var packed = JSON.parse(document.getElementById("assets").textContent), out = {};
  Object.keys(packed).forEach(function (p) {
    var bin = atob(packed[p][1]), n = bin.length, bytes = new Uint8Array(n);
    for (var i = 0; i < n; i++) bytes[i] = bin.charCodeAt(i);
    out[p] = URL.createObjectURL(new Blob([bytes], { type: packed[p][0] }));
  });
  window.ASSET = out;
  Array.prototype.forEach.call(document.querySelectorAll("[data-asset]"), function (el) {
    el.src = out[el.getAttribute("data-asset")];
  });
  var holder = document.getElementById("assets"); holder.parentNode.removeChild(holder);
})();
</script>
"""

def main():
    page = (TALK / "index.html").read_text()

    # the two brain scripts go inline
    def inline(m):
        code = (TALK / m.group(1)).read_text().replace("</script", "<\\/script")
        return "<script>" + code + "</script>"
    page, n = re.subn(r'<script src="([^"]+)" defer></script>', inline, page)
    assert n == 2, n

    # videos and pictures named in the html wait for the loader
    page = re.sub(r'\bsrc="((?:clips|stills|thumbs|figures)/[^"]+)"', r'data-asset="\1"', page)

    files = {}
    for folder in ("clips", "stills", "thumbs", "figures"):
        for f in sorted((TALK / folder).iterdir()):
            if f.suffix in MIME:
                files[folder + "/" + f.name] = [MIME[f.suffix], base64.b64encode(f.read_bytes()).decode()]
    holder = '<script id="assets" type="application/json">' + json.dumps(files) + "</script>\n"

    if len(sys.argv) > 1:
        saved = json.dumps(json.loads(Path(sys.argv[1]).read_text())).replace("</", "<\\/")
        page, n = re.subn(r'(<script id="layout-data" type="application/json">).*?(</script>)',
                          lambda m: m.group(1) + saved + m.group(2), page, count=1, flags=re.S)
        assert n == 1

    mark = '<script id="deck" type="application/json">'
    assert page.count(mark) == 1
    page = page.replace(mark, holder + LOADER + mark)

    out = HERE / "export"
    out.mkdir(exist_ok=True)
    (out / "drift_talk_offline.html").write_text(page)
    print("wrote", out / "drift_talk_offline.html", "%.1f MB" % (len(page.encode()) / 1e6), len(files), "files inside")

if __name__ == "__main__":
    main()
