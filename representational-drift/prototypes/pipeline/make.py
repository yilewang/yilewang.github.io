"""
Make index.html: a click-through prototype of "how we process the data", with made-up numbers.
A mouse hears 8 tones (low to high), 20 trials each, on 5 days; 3 neurons are recorded.
    python3 make.py
"""
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
N, S, T, DAYS = 3, 8, 20, 5
rng = np.random.default_rng(4)


def rotation(axis, deg):
    a = np.array(axis, float); a /= np.linalg.norm(a); t = np.radians(deg)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K


# day 1: each neuron likes one part of the tone range (rows: neurons, columns: tones)
tones = np.arange(S)
day1 = 0.35 + np.array([1.25 * np.exp(-0.5 * ((tones - c) / 1.5) ** 2) for c in (1.0, 3.5, 6.0)])
# later days: the same shape, turned and resized about its centre, plus a little change of its own
moves = [None, ((0.2, 1, 0.3), 28, 0.86), ((1, 0.2, -0.4), 46, 1.14), ((-0.3, 0.5, 1), 66, 0.8), ((1, 1, 0.2), 88, 1.08)]
truth = []
for mv in moves:
    if mv is None:
        truth.append(day1); continue
    axis, deg, size = mv
    c = day1.mean(1, keepdims=True)
    m = c + size * rotation(axis, deg) @ (day1 - c) + rng.normal(0, 0.02, day1.shape)
    truth.append(np.clip(m, 0.02, None))
trials = [np.clip(m[None] + rng.normal(0, 0.26, (T, N, S)), 0, None) for m in truth]
mean = [t.mean(0) for t in trials]

fits = []
B = (mean[0] - mean[0].mean(1, keepdims=True)).T            # tones x neurons, centred
for d in range(DAYS):
    c = mean[d].mean(1)
    A = (mean[d] - c[:, None]).T
    u, sv, vt = np.linalg.svd(A.T @ B)
    keep = np.diag([1, 1, np.sign(np.linalg.det(u @ vt))])
    turn = (u @ keep @ vt).T
    size = float((sv * np.diag(keep)).sum() / (A ** 2).sum())
    angle = float(np.arccos(np.clip((np.trace(turn) - 1) / 2, -1, 1)))
    axis = np.array([turn[2, 1] - turn[1, 2], turn[0, 2] - turn[2, 0], turn[1, 0] - turn[0, 1]])
    axis = axis / np.linalg.norm(axis) if np.linalg.norm(axis) > 1e-9 else np.array([0, 0, 1.0])
    gap = lambda X: float(np.linalg.norm(X - B, axis=1).mean())
    print(f"day {d + 1}: turn {np.degrees(angle):.0f} deg, resize x{size:.2f}, gap {gap(A):.2f} -> {gap(A @ turn.T):.2f} -> {gap(size * A @ turn.T):.2f}")
    fits.append({"axis": axis.round(5).tolist(), "angle": round(angle, 5), "size": round(size, 5), "c": c.round(4).tolist()})

data = {"N": N, "S": S, "T": T, "days": DAYS,
        "trials": [np.round(t, 2).tolist() for t in trials], "mean": [np.round(m, 3).tolist() for m in mean], "fit": fits}
page = (HERE / "template.html").read_text().replace("/*DATA*/", json.dumps(data))
(HERE / "index.html").write_text(page)
(HERE.parent.parent / "pipeline_data.json").write_text(json.dumps(data))   # the talk uses the same numbers
print("wrote index.html", len(page))
