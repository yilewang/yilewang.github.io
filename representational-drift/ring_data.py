"""
Make ring_data.json for the "real data" slide of the talk: one mouse's head-direction ring on its
first and last day, as 3D points, and the turn + resize that brings the first day onto the last.

    python3 ring_data.py <first_vs_last_3d_coordinates.csv> [mouse id, default A0668]

The csv has, per mouse, two panels: "No transform" and "Rotate -> scale". In the second panel the
last day is unchanged and the FIRST day has been aligned to it (the alignment was done in more
than 3 PCs). For the animation we split that move into a pure 3D turn, a resize, and whatever is
left over (the part of the alignment that a 3D turn cannot show).
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def main(source, mouse="A0668"):
    rows = [r for r in csv.DictReader(open(source)) if mouse in r["mouse"]]
    assert rows, f"no rows for {mouse}"

    def ring(panel, session):
        pick = sorted((r for r in rows if r["panel"] == panel and r["session"] == session),
                      key=lambda r: int(r["condition_index"]))
        return np.array([[float(r[c]) for c in ("PC1", "PC2", "PC3")] for r in pick]), pick[0]

    first, info1 = ring("No transform", "first day")
    last, info2 = ring("No transform", "last day")
    first_aligned, _ = ring("Rotate -> scale", "first day")
    last_check, _ = ring("Rotate -> scale", "last day")
    assert np.allclose(last, last_check), "expected the last day to be the fixed one"

    # best 3D turn R and resize s with  first_aligned ~ s * R first
    u, sv, vt = np.linalg.svd(first.T @ first_aligned)
    flip = np.diag([1, 1, np.sign(np.linalg.det(u @ vt))])
    turn = (u @ flip @ vt).T
    size = float((sv * np.diag(flip)).sum() / (first ** 2).sum())
    left_over = first_aligned - size * first @ turn.T
    angle = float(np.arccos(np.clip((np.trace(turn) - 1) / 2, -1, 1)))
    axis = np.array([turn[2, 1] - turn[1, 2], turn[0, 2] - turn[2, 0], turn[1, 0] - turn[0, 1]])
    axis = axis / np.linalg.norm(axis)

    def gap(a, b):
        return float(np.linalg.norm(a - b, axis=1).mean())

    data = {
        "mouse": mouse, "day_first": int(float(info1["day"])), "day_last": int(float(info2["day"])),
        "neurons": int(info1["n_neurons"]), "pcs": int(info1["n_pcs_in_alignment"]),
        "first": first.round(4).tolist(), "last": last.round(4).tolist(),
        "axis": axis.round(5).tolist(), "angle": round(angle, 5), "size": round(size, 5),
        "left_over": left_over.round(4).tolist(),
    }
    (HERE / "ring_data.json").write_text(json.dumps(data))
    print(f"{mouse}: day {data['day_first']} vs {data['day_last']}, {data['neurons']} neurons, {data['pcs']} PCs")
    print(f"turn {np.degrees(angle):.1f} deg, resize x{size:.3f}, mirror needed: {flip[2, 2] < 0}")
    print(f"left over after turn + resize: {(left_over ** 2).sum() / (first_aligned ** 2).sum():.1%} of the aligned ring")
    print(f"mean gap between the same directions: {gap(first, last):.3f} before, {gap(first_aligned, last):.3f} after")


if __name__ == "__main__":
    main(*sys.argv[1:])
