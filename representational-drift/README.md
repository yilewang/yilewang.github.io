# Representational drift, Day 1 → Day 10

A short [Manim](https://www.manim.community/) animation of representational
drift: the behavior (and what a downstream readout reports) stays the same,
while the neurons that carry it keep changing.

Video: [`output/representational_drift.mp4`](output/representational_drift.mp4) (about 70 seconds)

## What you see

**Part 1 – three panels, Day 1 to Day 10**

| Panel | What it shows | Over days |
| --- | --- | --- |
| The task | An animal running laps on a circular track | Never changes |
| The neurons | Heat map, one row per neuron, sorted by where it fired on Day 1 | The clean diagonal scrambles: neurons shift, fade out, or switch on |
| The readout | Decoded position against true position | Stays on the same line |

- **Follow one neuron:** one row is outlined and its tuning curve is drawn
  underneath. It fires near 165° on Day 1, near 55° on Day 5, and is almost
  silent by Day 9.
- **Re-sort trick:** on Day 10 the rows are re-ordered by where each neuron
  fires *today*. The diagonal comes back, so the map still exists – it is just
  carried by different neurons.

**Part 2 – geometry view**

The activity of all neurons is drawn as a ring in 3D. Over days the ring bends
and twists, but its shadow on the floor (the part the readout sees) does not
move. The drift only happens in directions the readout is blind to.

## The toy model (`drift_model.py`)

This is simulated data, built to illustrate the "hidden drift" idea. It is not
a fit to real recordings.

- 58 neurons with bump-shaped tuning curves; 48 are active on Day 1, 10 switch on later.
- Each day every neuron's preferred position takes a random step, and its
  strength wanders up and down.
- The readout has fixed weights that never change. A small part of the
  population activity (the part those weights listen to) is held constant;
  everything else is free to drift.
- The up/down axis of the 3D view is the change since Day 1 along the single
  hidden direction that changes the most.
- The random seed and the followed neuron were picked so that neuron is a
  clear example.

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
  (how many neurons), `SEED`, `FOLLOW` (which neuron to follow).
- `scenes.py`: captions, colors, and timing. `DriftMain` is part 1,
  `DriftGeometry` is part 2.
