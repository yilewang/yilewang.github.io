# One rotation, three different angles

A short 3D [Manim](https://www.manim.community/) animation. A cloud of points
is turned as one rigid object, yet its three main axes (its modes) end up at
three different angles from where they started. Because it is still a single
rotation, Procrustes alignment brings all three back.

Video: [`output/anisotropic_rotation.mp4`](output/anisotropic_rotation.mp4)

## What you see

A cloud of dots in 3D with its three main axes drawn as colored arrows: long
(mode 1), medium (mode 2) and short (mode 3). For each axis, a dashed line
marks where it pointed on Day 1, and a shaded fan shows how far it has moved
since. The angles are also written on the right.

1. **Same angle for every axis.** The cloud turns around the diagonal between
   its three axes. Every axis moves by the same amount (63° by Day 10).
   Procrustes rotates the cloud back.
2. **A different angle per axis.** The cloud turns around a line that lies
   close to mode 1. It is still one rigid rotation, but mode 1 moves 53°,
   mode 2 moves 87° and mode 3 moves 110°. Procrustes rotates the cloud back
   again, and all three axes return to their Day 1 directions.

## The idea in plain words

- A rigid rotation turns the whole cloud around one line.
- An axis that lies close to that line barely moves. An axis at right angles
  to it swings by the full angle.
- So "each mode drifts by a different amount" and "the drift is a rotation"
  can both be true at the same time.
- Procrustes looks for the best rotation of the whole cloud. It does not care
  how the movement is shared between the axes, so it undoes both cases exactly.
- In more than three dimensions a rotation can turn several separate planes at
  once, each by its own angle, so the modes can differ even more freely. The
  3D picture is the simplest case you can actually draw.

## The toy model (`rotation_model.py`)

Simulated data, built to illustrate the idea. It is not a fit to real
recordings.

- 90 points in 3D, with axis lengths 2.0, 1.3 and 0.8.
- Each day the cloud is turned a bit further around one fixed line
  (80° in total for the first case, 110° for the second).
- Procrustes is computed from the two clouds with an SVD. The script checks
  that it is the exact inverse of the drift and that the gap goes to zero.
- Which mode is the slow one is a choice. Change the rotation axis in `CASES`
  to put it next to a different mode.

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
