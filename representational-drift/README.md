# Representational drift, Day 1 → Day 10

A short [Manim](https://www.manim.community/) animation of representational
drift: the behavior stays the same while the neurons that carry it keep
changing. Part of that drift is hidden from the downstream readout, part of it
is not, and a readout that keeps re-tuning itself covers the rest.

Video: [`output/representational_drift.mp4`](output/representational_drift.mp4) (about 70 seconds)

## What you see

**Part 1 – three panels, Day 1 to Day 10**

| Panel | What it shows | Over days |
| --- | --- | --- |
| The task | An animal running laps on a circular track | Never changes |
| The neurons | Heat map, one row per neuron, sorted by where it fired on Day 1 | The clean diagonal scrambles: neurons shift, fade out, or switch on |
| The readout | Decoded position against true position, for two readouts | The frozen one (gray) drifts off target; the re-tuned one (color) stays on the line |

- **Two readouts:** one keeps its Day 1 weights forever, the other adjusts its
  weights a little every day. Only the second one stays accurate.
- **Follow four neurons:** four rows are outlined, each in its own color, and
  their tuning curves are drawn underneath (dashed = Day 1). They have four
  different fates: one moves and then goes silent, one barely changes, one
  keeps firing but moves far along the track, and one is silent at first and
  switches on around Day 7.
- **Re-sort trick:** on Day 10 the rows are re-ordered by where each neuron
  fires *today*. The diagonal comes back, so the map still exists – it is just
  carried by different neurons.

**Part 2 – geometry view**

The activity of all neurons is drawn as a ring in 3D. Its shadow on the floor
is what the frozen readout sees. Over days the ring bends up and down (drift
that readout cannot see), and the shadow also changes shape (drift that leaks
into what it sees). Drift is not perfectly hidden, which is why the frozen
readout goes off target and some re-tuning is needed.

## The toy model (`drift_model.py`)

This is simulated data, built to illustrate the idea. It is not a fit to real
recordings.

- 58 neurons with bump-shaped tuning curves; 48 are active on Day 1, 10 switch on later.
- Each day every neuron's preferred position takes a random step, and its
  strength wanders up and down.
- `LEAK` sets how much of the drift spills into what the Day 1 readout sees:
  0 means the drift is perfectly hidden, 1 means nothing is hidden. The video
  uses 0.5. How large this is in a real brain is an open, empirical question –
  here it is simply a knob.
- The frozen readout ends up about 15° off (it starts 3° off). The re-tuned
  readout stays about 4–6° off, changing its weights by roughly 15% a day.
- The 3D view shows only three directions: the two the readout uses, and the
  one hidden direction that changes the most (out of 56 hidden ones).
- The random seed and the four followed neurons were picked by hand so that
  they are clear examples of different fates.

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

- `drift_model.py`: `PREF_STEP` (how fast neurons drift), `LEAK`
  (how much drift the readout can see), `N_START` / `N_NEW`
  (how many neurons), `SEED`, `FOLLOW_SET` (which neurons to follow).
- `scenes.py`: captions, colors, and timing. `DriftMain` is part 1,
  `DriftGeometry` is part 2.
