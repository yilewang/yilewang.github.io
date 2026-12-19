"""
Make ring_data.json for the "real data" slide of the talk: three pictures side by side, each one
animal's activity on its first and on its last day as 3D points (first three PCs), and the turn
and the resize that bring one day onto the other.

    python3 ring_data.py <first_vs_last_3d_coordinates.csv> <vaidya_CM28_day1_vs_7_3d_points.json> \
                         <gonzalez_m187_LH_day6_vs_53_3d_points.json>

Every picture follows its source file's own alignment (made in more PCs than the three shown), see
follow(). The head-direction and Gonzalez pictures move the later day onto the earlier one; the
Vaidya picture moves day 1 onto day 7, as in its file.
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


def fit(first, last):
    u, sv, vt = np.linalg.svd(last.T @ first)
    keep = np.diag([1, 1, np.sign(np.linalg.det(u @ vt))])      # a rotation, never a mirror image
    turn = (u @ keep @ vt).T
    size = float((sv * np.diag(keep)).sum() / (last ** 2).sum())
    angle = float(np.arccos(np.clip((np.trace(turn) - 1) / 2, -1, 1)))
    axis = np.array([turn[2, 1] - turn[1, 2], turn[0, 2] - turn[2, 0], turn[1, 0] - turn[0, 1]])
    axis = axis / np.linalg.norm(axis)
    print(f"  turn {np.degrees(angle):.0f} deg, resize x{size:.2f}, gap {gap(first, last):.2f} -> "
          f"{gap(last @ turn.T, first):.2f} -> {gap(size * last @ turn.T, first):.2f}")
    return {"first": first.round(4).tolist(), "last": last.round(4).tolist(),
            "axis": axis.round(5).tolist(), "angle": round(angle, 5), "size": round(size, 5)}


def follow(first, last, aligned, name, later_moves=True):
    """Follow the source file's own alignment (made in more PCs than the three of the picture): day 1
    is moved onto the last day and ends exactly on the file's "Rotate -> scale" points. In the 3 PCs
    of the picture that is the best pure turn plus what the hidden PCs bring in ("extra"), then a resize."""
    u, sv, vt = np.linalg.svd(first.T @ aligned)
    keep = np.diag([1, 1, np.sign(np.linalg.det(u @ vt))])
    turn = (u @ keep @ vt).T
    size = float(np.sqrt((aligned ** 2).sum() / (first ** 2).sum()))   # a turn keeps the size: the rest is the resize
    angle = float(np.arccos(np.clip((np.trace(turn) - 1) / 2, -1, 1)))
    axis = np.array([turn[2, 1] - turn[1, 2], turn[0, 2] - turn[2, 0], turn[1, 0] - turn[0, 1]])
    axis = axis / np.linalg.norm(axis)
    if not later_moves:                      # as in the file: day 1 moves and ends exactly on the file's points
        extra = aligned / size - first @ turn.T
        print(name, f"turn {np.degrees(angle):.0f} deg, resize x{size:.2f}, gap {gap(first, last):.2f} -> "
              f"{gap(aligned / size, last):.2f} -> {gap(aligned, last):.2f}")
        return dict(first=first.round(4).tolist(), last=last.round(4).tolist(), move="first",
                    axis=axis.round(5).tolist(), angle=round(angle, 5), size=round(size, 5),
                    extra=extra.round(4).tolist())
    # The talk shows it the other way round: the LATER day is moved onto the earlier one. That is the
    # same alignment undone: turn back, then resize by 1/size. Each later-day point then ends as far
    # from its day-1 partner as in the file's result (seen in day 1's frame).
    extra = size * first - aligned @ turn
    back = 1 / size
    end = back * (last @ turn + extra)
    print(name, f"turn {np.degrees(angle):.0f} deg back, resize x{back:.2f}, gap {gap(first, last):.2f} -> "
          f"{gap(last @ turn + extra, first):.2f} -> {gap(end, first):.2f}")
    return dict(first=first.round(4).tolist(), last=last.round(4).tolist(), move="last",
                axis=axis.round(5).tolist(), angle=round(-angle, 5), size=round(back, 5),
                extra=extra.round(4).tolist())


def head_direction(source):
    rows = list(csv.DictReader(open(source)))
    name = [n for n in sorted({r["mouse"] for r in rows}) if SHOW[0] in n][0]
    mine = [r for r in rows if r["mouse"] == name]

    def ring(panel, session):
        pick = sorted((r for r in mine if r["panel"] == panel and r["session"] == session),
                      key=lambda r: int(r["condition_index"]))
        return np.array([[float(r[c]) for c in ("PC1", "PC2", "PC3")] for r in pick]), pick[0]

    first, info1 = ring("No transform", "first day")
    last, info2 = ring("No transform", "last day")
    aligned, _ = ring("Rotate -> scale", "first day")
    return dict(follow(first, last, aligned, SHOW[0]), title="Head direction (postsubiculum)", closed=True,
                region="Postsubiculum", task="head direction",
                who=f"mouse {SHOW[0]}, {int(info1['n_neurons'])} neurons", what="",
                day_first=int(float(info1["day"])), day_last=int(float(info2["day"])))


def belt(source):
    d = json.load(open(source))
    first = np.array(d["left_panel_no_transform"]["first_day_points"])
    last = np.array(d["left_panel_no_transform"]["last_day_points"])
    aligned = np.array(d["right_panel_rotate_then_scale"]["first_day_aligned_points"])
    return dict(follow(first, last, aligned, d["animal"], later_moves=False), title="Position on a track (CA1)",
                region="Hippocampus CA1", task="treadmill belt",
                closed=bool(d["close_the_line_into_a_ring"]),
                who=f"mouse {d['animal']}, {d['neurons']} neurons", what="",
                day_first=d["first_day"], day_last=d["last_day"])


def track(source):
    """Gonzalez: a linear track run in two directions, so each day is two separate lines of points."""
    d = json.load(open(source))
    first = np.array(d["left_panel_no_transform"]["first_day_points"])
    last = np.array(d["left_panel_no_transform"]["last_day_points"])
    aligned = np.array(d["right_panel_rotate_then_scale"]["first_day_aligned_points"])
    return dict(follow(first, last, aligned, d["recording"]), title="Position on a linear track (CA1)",
                region="Hippocampus CA1", task="linear track",
                closed=False, lines=[x["point_indices_in_order"] for x in d["lines_within_each_day"]],
                home={"spin": 0.78, "tip": 0.42},     # from the usual side, day 6 is seen end-on (a blob)
                who=f"mouse {d['recording']}, {d['neurons']} neurons", what="",
                day_first=d["first_day"], day_last=d["last_day"])


def main(csv_file, json_file, track_file):
    panels = [head_direction(csv_file), belt(json_file), track(track_file)]
    (HERE / "ring_data.json").write_text(json.dumps({"panels": panels}))


if __name__ == "__main__":
    main(*sys.argv[1:])
