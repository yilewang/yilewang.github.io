"""
Make ring_data.json for the "real data" slide of the talk: for every mouse, its head-direction
ring on the first and on the last day as 3D points (the "No transform" panel of the csv), and the
turn and the resize that bring the LAST day onto the FIRST day (the first day stays put; in the
csv's own aligned panel it is the other way round).

    python3 ring_data.py <first_vs_last_3d_coordinates.csv>

The turn and resize are worked out here, in the three PCs of the picture: the best pure rotation
(no mirror image) and one resize factor, by Procrustes. So the animation is a clean turn followed
by a clean resize. It is not the csv's own "Rotate -> scale" panel: that alignment was done in
more PCs than three, and its result cannot be reached by a pure turn in the picture. The gap that
the csv's alignment reaches is kept as "gap_csv", for comparison.
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
# The mice that go into the talk. With more than one, the slide shows a button per mouse.
SHOW = ["A0671"]


def gap(a, b):
    return float(np.linalg.norm(a - b, axis=1).mean())


def main(source):
    rows = list(csv.DictReader(open(source)))
    mice = []
    for name in sorted({r["mouse"] for r in rows}):
        mine = [r for r in rows if r["mouse"] == name]

        def ring(panel, session):
            pick = sorted((r for r in mine if r["panel"] == panel and r["session"] == session),
                          key=lambda r: int(r["condition_index"]))
            return np.array([[float(r[c]) for c in ("PC1", "PC2", "PC3")] for r in pick]), pick[0]

        first, info1 = ring("No transform", "first day")
        last, info2 = ring("No transform", "last day")
        csv_aligned, _ = ring("Rotate -> scale", "first day")
        u, sv, vt = np.linalg.svd(last.T @ first)
        keep = np.diag([1, 1, np.sign(np.linalg.det(u @ vt))])      # a rotation, never a mirror image
        turn = (u @ keep @ vt).T
        size = float((sv * np.diag(keep)).sum() / (last ** 2).sum())
        angle = float(np.arccos(np.clip((np.trace(turn) - 1) / 2, -1, 1)))
        axis = np.array([turn[2, 1] - turn[1, 2], turn[0, 2] - turn[2, 0], turn[1, 0] - turn[0, 1]])
        axis = axis / np.linalg.norm(axis)
        mice.append({
            "mouse": name.split("_")[0].replace("sub-", ""),
            "day_first": int(float(info1["day"])), "day_last": int(float(info2["day"])),
            "neurons": int(info1["n_neurons"]),
            "first": first.round(4).tolist(), "last": last.round(4).tolist(),
            "axis": axis.round(5).tolist(), "angle": round(angle, 5), "size": round(size, 5),
            "gap_csv": round(gap(csv_aligned, last), 3),
        })
        m = mice[-1]
        print(f"{m['mouse']}: day {m['day_first']} and {m['day_last']}, {m['neurons']} neurons, "
              f"turn {np.degrees(angle):.0f} deg, resize x{size:.2f}, gap {gap(first, last):.2f} -> "
              f"{gap(last @ turn.T, first):.2f} -> {gap(size * last @ turn.T, first):.2f}")
    mice = [m for m in mice if m["mouse"] in SHOW]
    (HERE / "ring_data.json").write_text(json.dumps({"mice": mice, "start": SHOW[0]}))


if __name__ == "__main__":
    main(*sys.argv[1:])
