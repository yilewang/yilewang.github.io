# Three ways to look at drift

Three short [Manim](https://www.manim.community/) scenes, each in its own file.
All data is simulated to illustrate the idea; none of it is real recordings.

| File | Scene | Video | What it shows |
| --- | --- | --- | --- |
| `drift_msd.py` | `DriftMSD` | [`output/DriftMSD.mp4`](output/DriftMSD.mp4) | The response to one stimulus wanders away from its Day 1 position. The squared distance (MSD) grows and levels off. |
| `trial_similarity.py` | `TrialSimilarity` | [`output/TrialSimilarity.mp4`](output/TrialSimilarity.mp4) | Trials on the same day look alike. The more days apart, the lower the cosine similarity. |
| `geometry_drift.py` | `GeometryDrift` | [`output/GeometryDrift.mp4`](output/GeometryDrift.mp4) | Drift that only rotates the code can be undone by Procrustes alignment. Drift that changes the shape cannot. |

## Render one scene

```bash
pip install -r requirements.txt
```

```bash
manim -pqh drift_msd.py DriftMSD
```

```bash
manim -pqh trial_similarity.py TrialSimilarity
```

```bash
manim -pqh geometry_drift.py GeometryDrift
```

```bash
manim -pqh drift_subspace.py DriftSubspace
```

Or render all three into `output/`:

```bash
./render.sh
```

Needs Python, ffmpeg, and Manim's system libraries (cairo and pango).
LaTeX is not needed: every label is drawn with `Text`.

## Notes on each scene

**DriftMSD**

- The centre takes four steps (Day 2, 7, 14, 28), each shorter than the last,
  so the distance from Day 1 levels off.
- The plot shows the squared distance of that one centre from Day 1, against
  the number of days since Day 1.
- The 3D plot turns slowly around its own vertical axis. Manim's ambient
  camera rotation turns the camera around the screen centre, which would
  swing an off-centre plot across the screen, so the plot turns instead.
  For the same reason the path is drawn directly rather than with `TracedPath`.

**TrialSimilarity**

- The population slides from one activity pattern to another that uses
  different neurons, by the same amount every day. Trial noise is set so two
  Day 1 trials have a cosine similarity of about 0.95.
- The number on screen is the real cosine similarity of the two columns shown
  (0.95, then about 0.92 for Day 7, then about 0.12 for Day 28).
- The matrix holds 3 trials for each of days 1, 2, 7, 14 and 28. The small
  plot is the average similarity for each number of days apart.

**GeometryDrift**

- The percentages are computed from the points:
  `1 - (mismatch after the best rotation) / (mismatch before)`.
- Left: three 30° turns about one axis plus small shifts. Rotating back
  removes 100% of the drift.
- Right: every point moves on its own, and the red and blue points trade
  places. The random seed was picked so that the best rotation removes about
  1%. A swap of two points is partly a rotation, so with most seeds rotation
  removes more than that.
- Last beat: a mix of a 60° turn and the shape change, tuned so rotation
  removes 50%. The label "e.g. bauer, marks movie" is the text asked for;
  the 50% describes this toy mix, not a measurement of those datasets.
- If the best fit from `scipy.linalg.orthogonal_procrustes` is a mirror image,
  it is replaced by the best true rotation.

### `DriftSubspace` (about 37 s)

Asks where drift falls: inside the Day-1 coding plane, or in the direction that plane
cannot see (the null space). It splits one drift arrow into those two parts, defines
α as the share of drift inside the plane, shows three cases (all inside, all outside,
random), and ends with a bar chart.

- The formula uses `MathTex` when LaTeX is installed and plain text otherwise.
- In a 3-neuron picture with a 2D plane, chance is 2 of 3 directions (0.67), not the
  lower values real data gives. The four "random" arrows are the draw, out of 200
  seeded draws, whose α is closest to that chance value.
- The bars in the last part are made-up example values, not measurements.
