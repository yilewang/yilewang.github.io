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
| Four single neurons | Tuning curves of the four outlined rows, stacked (dashed = Day 1) | Each one changes in its own way |

- **In sync:** a white line marks where the mouse is right now, on the heat
  map and on the tuning curves. A dot rides each curve at that position.
- **Four fates:** the yellow neuron moves and then goes silent, the blue one
  barely changes, the green one keeps firing but moves far along the track,
  and the pink one is silent at first and switches on around Day 7.
- **Re-sort step:** on Day 10 the rows are re-ordered by where each neuron
  fires *today*. The diagonal comes back, so the map still exists – it is just
  carried by different neurons.

## The toy model (`drift_model.py`)

This is simulated data, built to illustrate the idea. It is not a fit to real
recordings, and it does not try to explain why behavior stays stable.

- 58 neurons with bump-shaped tuning curves; 48 are active on Day 1, 10 start silent.
- Each day every neuron's preferred position takes a random step, and its
  strength wanders up and down.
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

- `drift_model.py`: `PREF_STEP` (how fast neurons drift), `N_START` / `N_NEW`
  (how many neurons), `SEED`, `FOLLOW_SET` (which neurons to follow).
- `scenes.py`: captions, colors, and timing.
