"""
Build the talk web page: one self-contained file, talk/index.html.

It takes the click-through pieces that Manim Slides rendered (slides/Talk.json),
puts them inside talk_template.html, and adds the saved layout (talk_layout.json:
where the video and the text boxes sit on each slide).

    manim-slides render --quality=h --fps 30 talk.py Talk
    python build_talk.py
"""
import base64
import json
from pathlib import Path

HERE = Path(__file__).parent
# the slides of the talk, and how many click-through pieces each one has
SLIDES = [
    {"title": "Cover", "clips": 0},
    {"title": "Video 1", "clips": 1},
    {"title": "Video 2", "clips": 4},
]
DEFAULT_VIDEO = {"x": 160, "y": 150, "w": 1600}        # on a 1920 x 1080 slide


def text(ident, y, size, words, **more):
    return {"id": ident, "x": 160, "y": y, "w": 1600, "size": size, "text": words,
            "color": "#e6e9ef", **more}


def default_layout():
    cover = {"video": dict(DEFAULT_VIDEO), "texts": [
        text("cover-title", 330, 92, "Geometry of Representational Drift\nacross brains",
             bold=True, align="center"),
        text("cover-author", 640, 48, "Yile Wang", align="center"),
        text("cover-event", 730, 36, "MoMo meeting · 12/15/26", align="center", color="#8b93a1"),
    ]}
    videos = [{"video": dict(DEFAULT_VIDEO), "texts": [
        text(f"title{i}", 48, 54, "Title: press Edit, then click here to type", bold=True)]}
        for i in (1, 2)]
    return {"slides": [cover] + videos}


def main():
    pieces = json.loads((HERE / "slides" / "Talk.json").read_text())["slides"]
    assert len(pieces) == sum(s["clips"] for s in SLIDES), "pieces do not match SLIDES"
    videos = []
    for piece in pieces:
        data = base64.b64encode(Path(piece["file"]).read_bytes()).decode()
        videos.append(f'      <video muted playsinline preload="auto" '
                      f'src="data:video/mp4;base64,{data}"></video>')

    layout_file = HERE / "talk_layout.json"
    layout = json.loads(layout_file.read_text()) if layout_file.exists() else default_layout()
    deck = {"version": 2, "slides": SLIDES}

    page = (HERE / "talk_template.html").read_text()
    page = page.replace("/*VIDEOS*/", "\n".join(videos))
    page = page.replace("/*DECK*/", json.dumps(deck))
    page = page.replace("/*LAYOUT*/", json.dumps(layout))
    out = HERE / "talk" / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page)
    print(f"wrote {out} ({out.stat().st_size / 1e6:.1f} MB, {len(videos)} pieces)")


if __name__ == "__main__":
    main()
