"""
Build the talk web page in talk/: index.html, the clips and their still frames.

It takes the click-through pieces that Manim Slides rendered (slides/Talk.json),
puts them inside talk_template.html, and adds the saved layout (talk_layout.json:
where the video and the text boxes sit on each slide).

    manim-slides render --quality=h --fps 30 talk.py Talk
    python build_talk.py
"""
import json
import shutil
import subprocess
from pathlib import Path

HERE = Path(__file__).parent
# the slides of the talk, and how many click-through pieces each one has
SLIDES = [
    {"title": "Cover", "clips": 0},
    {"title": "Video 1", "clips": 1},
    {"title": "Video 2", "clips": 9, "papers": "figures/papers.webp",   # a figure shown by a click on the empty top right
     "loop": True, "loopBefore": True, "loopFirst": True, "instant": 2,
     # after the last step, one more click: a white band with this question flies in
     "banner": "What is the structure of\nrepresentational drift?"},
    {"title": "Brain regions", "clips": 0, "atlas": True},
    {"title": "Geometry", "clips": 3, "halves": True},
    # real data in 3D (the points come from ring_data.json, made by ring_data.py): two pictures side
    # by side; a click on a picture turns its last day onto its first day, the next click resizes it
    {"title": "Real data", "clips": 0, "ring": True},
    # a figure (a file in figures/, copied to talk/figures/), on a white card
    # (one more click: a white band with the conclusion flies in)
    {"title": "Summary", "clips": 0, "figure": "figures/summary.webp", "bannerSize": 64,
     "banner": "Our preliminary data suggest that representational drift\nis predominantly linear across the brain"},
    # a backup slide (hidden: Next and Back pass over it; a press on its small picture in the strip
    # opens it). Its figure is made by make_trajectories.py.
    {"title": "Trajectories", "clips": 0, "figure": "figures/trajectories.webp"},
    # how the data are processed, drawn by the page itself in 7 click steps (the numbers come from
    # pipeline_data.json, made by prototypes/pipeline/make.py). The page puts it after the brain slide.
    # after its last step, one more click: a white band with this question flies in
    {"title": "Data processing", "clips": 0, "pipe": 7,
     "banner": "Can linear transformation align\nneural representation from drift?"},
]
# Which Manim Slides decks the pieces come from, in order. The last piece of the Geometry deck is
# not a clip of its own: it is cut into a left and a right half, each played by a click on it.
DECKS = ["Talk", "Geometry"]
# The 3D brain (talk/atlas/, made by build_atlas.py). The shapes in atlas_data.js come in this
# order, after the whole-brain shell. Names and colours of the regions in the talk:
ATLAS_REGIONS = [
    ["Hippocampus CA1", "#ff9766"],
    ["Posterior parietal cortex", "#bb96ff"],
    ["Visual cortex", "#4fdbc7"],
    ["Auditory cortex", "#61aaff"],
    ["Retrosplenial cortex", "#ffd166"],
    ["Orbitofrontal cortex", "#ff7eb6"],
    ["Medial prefrontal cortex", "#a3e635"],
    ["Postsubiculum", "#d9b38c"],
    ["Anterior cingulate cortex", "#f2665f"],
]
# What each region's panel shows: the type of region (left filter bar) and its datasets. Per
# dataset: the task type (right filter bar), which moving picture to show, a short description,
# and the tracking numbers. Add "figure": "figures/<file>" to show the geometry alignment figure.
def _set(name, domain, picture, kind, task, span, sessions, neurons, animals, method):
    return dict(name=name, domain=domain, picture=picture, kind=kind, task=task, span=span,
                sessions=sessions, neurons=neurons, animals=animals, method=method, cite=CITE.get(name, ""))


# The paper to credit for each dataset, shown in a light font under the region's name tag.
CITE = {
    "Marks": "Marks & Goard, 2021", "Ziv": "Deitch et al., 2021", "Bauer": "Bauer et al., 2024",
    "Noda": "Noda et al., 2025", "Aschauer": "Aschauer et al., 2022",
    "Franco": "Franco & Goard, 2024", "Harvey": "Driscoll et al., 2017",
    "Muysers": "Muysers et al., 2024", "ACC": "Descamps et al., 2026",
    "Gonzalez": "Gonzalez et al., 2019", "Vaidya": "Vaidya et al., 2025", "Climer": "Climer et al., 2025",
    "Keinath": "Keinath et al., 2022", "Peyrache": "Skromne Carrasco et al., 2026",
}


VIEW, LISTEN, TRACK, ARENA, MAZE, CHOICE = ("Passive viewing", "Passive listening", "Linear track", "Open arena",
                                            "Maze", "Economic choice")
ATLAS_INFO = {
    "Visual cortex": {"type": "Sensory cortex", "sets": [
        _set("Marks", VIEW, "viewing", "Passive viewing", "Head-fixed; drifting gratings and a natural movie",
             "5\u20137 weeks", "5\u20137, weekly", "3,318", "12 mice", "two-photon imaging"),
        _set("Ziv", VIEW, "viewing", "Passive viewing", "Head-fixed; a natural movie, six visual areas",
             "3 days", "3", "60,796", "328 fields of view", "two-photon imaging"),
        _set("Bauer", VIEW, "viewing", "Passive viewing", "Head-fixed; 12 drifting grating directions",
             "21\u201330 days", "12\u201317", "1,104", "6 mice", "two-photon imaging")]},
    "Auditory cortex": {"type": "Sensory cortex", "sets": [
        _set("Noda", LISTEN, "listening", "Passive listening", "Head-fixed; 34 sounds (pure tones and complex sounds)",
             "23 days", "5\u20138", "4,216", "9 mice", "two-photon imaging"),
        _set("Aschauer", LISTEN, "listening", "Passive listening", "Head-fixed; 34 sounds (pure tones and complex sounds)",
             "7 days", "4", "21,830", "12 mice", "two-photon imaging")]},
    "Retrosplenial cortex": {"type": "Association cortex", "sets": [
        _set("Franco", MAZE, "maze", "Virtual T-maze", "Head-fixed; the context tells which way to turn",
             "5 days", "5", "3,646", "6 mice", "two-photon imaging")]},
    "Posterior parietal cortex": {"type": "Association cortex", "sets": [
        _set("Harvey", MAZE, "maze", "Virtual T-maze", "Head-fixed; a visual cue tells which way to turn",
             "7\u201327 days", "8\u201320", "184", "5 mice", "two-photon imaging")]},
    "Orbitofrontal cortex": {"type": "Frontal cortex", "sets": [
        _set("Zhang", CHOICE, "choice", "Economic choice", "Head-fixed; choose between two juice offers, cued by odor",
             "3\u20137 sessions", "3\u20137", "246", "7 mice", "two-photon imaging")]},
    "Medial prefrontal cortex": {"type": "Frontal cortex", "sets": [
        _set("Muysers", MAZE, "maze", "Odor-guided M-maze", "Freely moving; an odor tells which arm to run to",
             "24 days", "13", "496", "7 mice", "miniscope imaging")]},
    "Anterior cingulate cortex": {"type": "Frontal cortex", "sets": [
        _set("ACC", ARENA, "arena", "Open arena with objects", "Freely moving; exploring objects in an arena",
             "8 days", "8", "3,442", "7 mice", "miniscope imaging")]},
    "Hippocampus CA1": {"type": "Hippocampal formation", "sets": [
        _set("Gonzalez", TRACK, "track", "Linear track", "Freely moving; running back and forth on a 1.5 m track",
             "10 days", "10", "9,636", "9 mice", "miniscope imaging"),
        _set("Vaidya", TRACK, "track", "Linear treadmill", "Head-fixed; two reward places that swap in blocks",
             "7 days", "7", "2,511", "10 mice", "two-photon imaging"),
        _set("Climer", TRACK, "track", "Virtual linear track", "Head-fixed; a 3 m track in virtual reality",
             "5 days", "5", "3,059", "23 mice", "two-photon imaging"),
        _set("Keinath", ARENA, "arena", "Open arena", "Freely moving; the same square arena every 6 days",
             "31 days", "6", "300", "5 mice", "miniscope imaging")]},
    "Postsubiculum": {"type": "Hippocampal formation", "sets": [
        _set("Peyrache", ARENA, "direction", "Open arena (head direction)", "Freely moving; exploring an open arena",
             "7 sessions", "7", "374", "8 mice", "miniscope imaging")]},
}
DEFAULT_VIDEO = {"x": 0, "y": 0, "w": 1920}            # the video covers the whole 1920 x 1080 slide
# Each clip is set into a full-slide frame: the picture sits at INSET, and the rest of the frame is
# filled with the clip's own background (taken from its top-left corner). The slide then has no
# edge between "video" and "background", so no browser can show them in two different colours.
INSET = {"x": 160, "y": 150, "w": 1600, "h": 900}
FRAME = ("split[a][b];[a]crop=16:16:0:0,scale=1920:1080:flags=neighbor[back];"
         "[b]scale={w}:{h}:flags=lanczos[front];[back][front]overlay={x}:{y},").format(**INSET)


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
    brain = {"video": dict(DEFAULT_VIDEO), "atlas": {"x": 160, "y": 150, "w": 1600}, "texts": [
        text("brain-title", 48, 54, "Brain regions in this talk", bold=True),
        text("brain-credit-mouse", 1010, 22, "Mouse brain: Allen Mouse Brain Common Coordinate Framework"
             " (CCFv3), Wang et al. (2020).  Drag to turn the brain.", color="#8b93a1"),
    ]}
    geometry = {"video": dict(DEFAULT_VIDEO), "texts": [
        text("geometry-title", 48, 54, "Title: press Edit, then click here to type", bold=True)]}
    real = {"video": dict(DEFAULT_VIDEO), "texts": [
        text("ring-title-three", 48, 54, "Real data: first day and last day", bold=True),
        text("ring-credit-four", 1010, 30, "Skromne Carrasco et al., 2026;  Vaidya et al., 2025;  Gonzalez et al., 2019", color="#8b93a1"),
    ]}
    summary = {"video": dict(DEFAULT_VIDEO), "figure": {"x": 380, "y": 150, "w": 1160}, "texts": [
        text("summary-title", 48, 54, "Summary across brain regions", bold=True),
        # an equation, drawn as a fraction ("^2" is a small raised 2). "late": added to a talk whose
        # saved edits were made before this box existed. It can be moved and resized, not retyped.
        dict(text("summary-equation", 700, 30, "", frac=["between^2 − within^2", "1 − within^2"], late=True),
             x=1562, w=340, align="center"),
        dict(text("summary-equation-decoding", 300, 23, "", lead="Relative decoding accuracy =", late=True,
                  frac=["cross-day accuracy − chance", "same-day accuracy − chance"]),
             x=1550, w=364, align="center")]}
    backup = {"video": dict(DEFAULT_VIDEO), "figure": {"x": 110, "y": 170, "w": 1700}, "hidden": True, "texts": [
        text("trajectories-title", 48, 54, "Neural representation trajectories", bold=True)]}
    pipe = {"video": dict(DEFAULT_VIDEO), "texts": [
        text("pipe-title", 48, 54, "From recordings to a shape in neuron space", bold=True)]}
    return {"slides": [cover] + videos + [brain, geometry, real, summary, backup, pipe]}


TAGS = ["-c:v", "libx264", "-crf", "16", "-preset", "slow", "-colorspace", "bt709",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
        "-movflags", "+faststart", "-an"]


def encode(source, target, crop="", more=()):
    """Re-encode with the colour standard written into the file (BT.709). Without it, browsers
    guess, and some show the video darker than the still pictures."""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(source), "-vf", crop +
                    "scale=in_color_matrix=bt601:in_range=tv:out_color_matrix=bt709:out_range=tv,"
                    "format=yuv420p", *TAGS, *more, str(target)], check=True)


def main():
    decks = [json.loads((HERE / "slides" / f"{deck}.json").read_text())["slides"] for deck in DECKS]
    # the last three pieces of the Talk deck play round and round, each after one of the last three steps
    loop_first = decks[0].pop()                 # an empty chart (after the drift)
    loop_before = decks[0].pop()                # the fixed decoder only
    loop = decks[0].pop()                       # behavior and fixed decoder
    pieces = [p for deck in decks for p in deck]
    halves = pieces.pop()                       # the last piece of the Geometry deck
    assert len(pieces) == sum(s["clips"] for s in SLIDES), "pieces do not match SLIDES"
    out = HERE / "talk"
    for folder in ("clips", "stills"):
        shutil.rmtree(out / folder, ignore_errors=True)
        (out / folder).mkdir(parents=True)
    videos = ['      <img id="still" alt="">']
    for n, piece in enumerate(pieces, start=1):
        clip = out / "clips" / f"{n:02d}.mp4"
        encode(piece["file"], clip, FRAME)
        # a picture of the first and of the last frame, shown until the video itself is ready
        for seek, name in ((["-ss", "0"], "start"), (["-sseof", "-0.05"], "end")):
            subprocess.run(["ffmpeg", "-v", "error", "-y", *seek, "-i", str(clip), "-frames:v", "1",
                            "-vf", "scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24",
                            "-update", "1", str(out / "stills" / f"{n:02d}_{name}.png")], check=True)
        videos.append(f'      <video muted playsinline preload="auto" src="clips/{n:02d}.mp4"></video>')
    # one second of plain background in the same full-slide frame, for the slides without video
    encode(pieces[0]["file"], out / "clips" / "bg.mp4", "crop=16:16:0:0,scale=1920:1080:flags=neighbor,",
           ("-t", "1"))
    # the piece that keeps playing after the last step of Video 2, until the next click
    encode(loop["file"], out / "clips" / "loop.mp4", FRAME)
    videos.append('      <video id="loopClip" muted playsinline loop preload="auto" src="clips/loop.mp4"></video>')
    encode(loop_before["file"], out / "clips" / "loop_before.mp4", FRAME)
    videos.append('      <video id="loopClipBefore" muted playsinline loop preload="auto" src="clips/loop_before.mp4"></video>')
    encode(loop_first["file"], out / "clips" / "loop_first.mp4", FRAME)
    videos.append('      <video id="loopClipFirst" muted playsinline loop preload="auto" src="clips/loop_first.mp4"></video>')
    videos.append('      <div id="halves">')
    for side, crop in (("left", "crop=iw/2:ih:0:0,"), ("right", "crop=iw/2:ih:iw/2:0,")):
        encode(halves["file"], out / "clips" / f"half_{side}.mp4", FRAME + crop)
        videos.append(f'        <video muted playsinline preload="auto" data-side="{side}" '
                      f'src="clips/half_{side}.mp4"></video>')
    videos.append('      </div>')

    layout_file = HERE / "talk_layout.json"
    layout = json.loads(layout_file.read_text()) if layout_file.exists() else default_layout()
    deck = {"version": 2, "slides": SLIDES, "atlas": {"regions": ATLAS_REGIONS, "info": ATLAS_INFO,
                      "types": ["Sensory cortex", "Association cortex", "Frontal cortex", "Hippocampal formation"],
                      "domains": [VIEW, LISTEN, TRACK, ARENA, MAZE],   # no square for CHOICE
                      # regions left off the brain for now (to bring one back, take it out of this list)
                      "hidden": ["Orbitofrontal cortex"]},
            "ring": json.loads((HERE / "ring_data.json").read_text()),
            "pipe": json.loads((HERE / "pipeline_data.json").read_text())}

    shutil.rmtree(out / "figures", ignore_errors=True)
    shutil.copytree(HERE / "figures", out / "figures")
    page = (HERE / "talk_template.html").read_text()
    page = page.replace("/*VIDEOS*/", "\n".join(videos))
    page = page.replace("/*DECK*/", json.dumps(deck))
    page = page.replace("/*LAYOUT*/", json.dumps(layout))
    (out / "index.html").write_text(page)
    print(f"wrote {out}/index.html with {len(pieces)} clips")
    make_thumbs(out)


def make_thumbs(out):
    """Small pictures of every step, for the strip in the control bar (needs node and Playwright)."""
    import socket
    import time
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        port = probe.getsockname()[1]
    (out / "thumbs").mkdir(exist_ok=True)
    server = subprocess.Popen(["python3", "-m", "http.server", str(port), "--bind", "127.0.0.1"], cwd=out,
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        time.sleep(1)
        subprocess.run(["node", str(HERE / "thumbs.js"), f"http://127.0.0.1:{port}/index.html", str(out / "thumbs")],
                       check=True, timeout=180)
    except Exception as problem:               # the talk still works without them: plain grey tiles
        print("no small pictures this time:", problem)
    finally:
        server.terminate()


if __name__ == "__main__":
    main()
