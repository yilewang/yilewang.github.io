# Representational drift, Day 1 → Day 10

A short [Manim](https://www.manim.community/) animation of representational
drift: the behavior stays the same while the neurons that carry it keep
changing, so one neuron does not stand for one thing forever.

Video: [`output/representational_drift.mp4`](output/representational_drift.mp4)

## What you see

Three columns that move together, with a day counter on top:

| Column | What it shows | Over days |
| --- | --- | --- |
| The task | A mouse running laps on a circular track | Never changes |
| All the neurons | Heat map, one row per neuron, sorted by where it fired on Day 1 | The clean diagonal scrambles: neurons shift, fade out, or switch on |
| 20 of these neurons | Tuning curves of 20 of the neurons, stacked as white traces (x-axis = position on the track) | The bumps shift, shrink, or appear |

- **In sync:** a marker shows where the mouse is right now, on the heat map
  (white line) and on the stacked traces (blue band).
- **Re-sort step:** on Day 10 the rows are re-ordered by where each neuron
  fires *today*. The diagonal comes back, so the map still exists – it is just
  carried by different neurons. The stacked traces are re-ordered the same way.

## The toy model (`drift_model.py`)

This is simulated data, built to illustrate the idea. It is not a fit to real
recordings, and it does not try to explain why behavior stays stable.

- 58 neurons with bump-shaped tuning curves; 48 are active on Day 1, 10 start silent.
- Each day every neuron's preferred position takes a random step, and its
  strength wanders up and down.
- The 20 traces are every third row or so of the heat map, top to bottom.

Check the numbers without rendering anything:

```bash
python drift_model.py
```

## Render it yourself

Needs Python, ffmpeg, and Manim's system libraries (cairo and pango). No LaTeX needed.

```bash
pip install -r requirements.txt
```

```bash
./render.sh
```

For a quick low-quality draft:

```bash
./render.sh -ql
```

## Things to tweak

- `drift_model.py`: `PREF_STEP` (how fast neurons drift), `N_START` / `N_NEW`
  (how many neurons), `SEED`.
- `scenes.py`: `SHOWN` (how many traces in the third column), captions,
  colors, and timing.

## The talk as a web page

`talk/index.html` is one self-contained page that plays the clips step by step
(right arrow = next, left arrow = back) and has an edit mode (press `E`) for
moving, resizing and retyping the boxes on each slide.

```bash
manim-slides render --quality=h --fps 30 talk.py Talk
python build_talk.py
```

- `clips.py` holds the animations (`Video1`, `Video2`), `talk.py` cuts them into
  click-through pieces, and `build_talk.py` puts the pieces into `talk_template.html`.
- Edits made in the page are kept in the browser. "Save page" downloads a copy with
  the edits inside it. To make edits permanent here, save the text from "Show layout"
  as `talk_layout.json` and run `build_talk.py` again.

### The brain regions slide

The last slide shows a 3D mouse brain (Allen Mouse Brain Common Coordinate Framework, CCFv3,
Wang et al. 2020) with the nine regions of the talk in colour. Drag it to turn it, scroll to zoom,
double click to reset. `build_atlas.py` makes `talk/atlas/atlas_data.js` from the atlas (fetched
with brainglobe-atlasapi). The regions, by their atlas labels: CA1, PTLp (posterior parietal),
VIS (visual), AUD (auditory), RSP (retrosplenial), ORB (orbitofrontal), PL + ILA (medial
prefrontal), POST (postsubiculum), ACA (anterior cingulate). `three.min.js` is the three.js
library (MIT licence).

### The geometry slide

`geometry.py` (scene `Geometry`) makes the last slide: two tuning curves in the same axes, with one colour bar for the
stimulus (sound frequency, dark = low, light = high), the two plots folding into one picture with
neuron 1 against neuron 2, and that picture splitting into "Geometry preserved" and "Geometry
deformed". Its last piece is cut by `build_talk.py` into a left and a right half; on the page a
click on a half plays it (left: the shape turns and moves, right: the shape is bent).

    manim-slides render --quality=h --fps 30 geometry.py Geometry
