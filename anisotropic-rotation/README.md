# A rotation with more than one speed

A short [Manim](https://www.manim.community/) animation about drift that is a
rotation, but not the same rotation for every mode: the big modes of a
representation turn slowly, the small ones turn fast. Procrustes alignment
still closes the gap completely, and that is exactly why the different speeds
are easy to miss.

Video: [`output/anisotropic_rotation.mp4`](output/anisotropic_rotation.mp4)

## What you see

1. **The usual picture.** A cloud of points (one point per stimulus) turns a
   little every day, like one rigid object. Procrustes finds the one turn that
   puts it back. One angle describes everything.
2. **One turn per mode.** Three modes of the same representation, each drawn as
   an arrow on its own dial. Arrow length is the size of the mode. Over ten
   days the biggest mode turns 3° a day, the middle one 8°, the smallest 16°.
   A plot on the right draws the turn of each mode against the day.
3. **Procrustes still closes the gap.** Without alignment the match to Day 1
   has dropped to 52%. Procrustes brings it back to 100% with a single matrix,
   which undoes all three turns at once. The three speeds are hidden inside
   that matrix.

## The idea in plain words

- In two dimensions a rotation is one angle. In many dimensions a rotation is
  a set of angles, one per plane. They do not have to be equal.
- Procrustes looks for the best rotation of the whole space. Any set of
  per-plane angles is still a rotation, so Procrustes can undo it exactly.
- So "Procrustes closes the gap" tells you the drift is a rotation. It does
  not tell you that every mode drifts at the same rate.
- To see the rates, measure the turn mode by mode instead of looking only at
  the overall fit.

## The toy model (`rotation_model.py`)

Simulated data, built to illustrate the idea. It is not a fit to real
recordings.

- 30 neurons, 60 stimuli, three modes with sizes 1.0, 0.7 and 0.45.
- Each mode turns in its own plane, towards a fresh direction, at its own
  constant speed.
- Which modes are fast is a choice. Here the small modes are the fast ones;
  swap the numbers in `RATES_DEG` to try the opposite.
- `measured_angles_deg` recovers each mode's turn from the data alone: it
  compares where a mode points on Day 1 with where the same stimulus pattern
  points on a later day.

Check the numbers without rendering anything:

```bash
python rotation_model.py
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
