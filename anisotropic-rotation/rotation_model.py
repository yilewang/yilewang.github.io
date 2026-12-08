"""
Toy model: a representation that rotates over days, with a different
rotation speed for each mode.

* The representation is a matrix X (neurons x stimuli). It has three modes
  (principal components): a big one, a medium one and a small one.
* Each day the representation is turned by a rotation R:  X_day = R @ X_day1.
  R is a true rotation (it preserves all lengths and angles), but it turns
  each mode in its own plane by its own angle.
* Because R is a rotation, Procrustes alignment undoes it exactly.
  The per-mode speeds are hidden inside the single matrix Procrustes returns.

Check the numbers without Manim:

    python rotation_model.py
"""
import numpy as np

N = 30                 # neurons
P = 60                 # stimuli
DAYS = 10
SIZES = np.array([1.0, 0.7, 0.45])     # singular value of each mode (big -> small)
RATES_DEG = np.array([3.0, 8.0, 16.0])  # turn per day of each mode, in degrees
SEED = 0


class RotationModel:
    def __init__(self, seed=SEED):
        rng = np.random.default_rng(seed)
        k = len(SIZES)
        # 2k orthonormal directions in neuron space: the k modes (U) and, for
        # each mode, one fresh direction (W) that it turns towards.
        q, _ = np.linalg.qr(rng.normal(size=(N, 2 * k)))
        self.U, self.W = q[:, :k], q[:, k:]
        # stimulus patterns of the modes (orthonormal rows)
        s = np.linspace(0, 2 * np.pi, P, endpoint=False)
        v = np.vstack([np.cos(s), np.sin(s), np.cos(2 * s)])
        self.V = v / np.linalg.norm(v, axis=1, keepdims=True)
        self.X1 = self.U @ np.diag(SIZES) @ self.V

    def angles_deg(self, day):
        """True turn of each mode since Day 1 (day may be fractional)."""
        return RATES_DEG * (day - 1)

    def rotation(self, day):
        """The rotation matrix R for this day (N x N, orthogonal)."""
        r = np.eye(N)
        for u, w, a in zip(self.U.T, self.W.T, np.radians(self.angles_deg(day))):
            r += (np.cos(a) - 1) * (np.outer(u, u) + np.outer(w, w))
            r += np.sin(a) * (np.outer(w, u) - np.outer(u, w))
        return r

    def X(self, day):
        return self.rotation(day) @ self.X1

    def match(self, day):
        """How well this day matches Day 1 with no alignment (1 = identical)."""
        x = self.X(day)
        return float(np.sum(self.X1 * x) / np.sum(self.X1 ** 2))

    def procrustes(self, day):
        """Best rotation Q that maps this day's data back onto Day 1."""
        a, _, bt = np.linalg.svd(self.X1 @ self.X(day).T)
        return a @ bt

    def match_after_procrustes(self, day):
        x = self.procrustes(day) @ self.X(day)
        return float(np.sum(self.X1 * x) / np.sum(self.X1 ** 2))

    def measured_angles_deg(self, day):
        """Turn of each mode, measured from the data alone: compare where each
        mode points on Day 1 with where the same stimulus pattern points today."""
        today = self.X(day) @ self.V.T / SIZES          # mode directions today
        cos = np.sum(self.U * today, axis=0)
        return np.degrees(np.arccos(np.clip(cos, -1, 1)))


if __name__ == "__main__":
    m = RotationModel()
    r = m.rotation(DAYS)
    print("R is a rotation (R R^T = I):", np.allclose(r @ r.T, np.eye(N)))
    print("day | match, no alignment | match after Procrustes | measured turn per mode (deg)")
    for d in range(1, DAYS + 1):
        print(f"{d:3d} | {m.match(d):19.2f} | {m.match_after_procrustes(d):22.2f} | "
              f"{np.round(m.measured_angles_deg(d), 1).tolist()}")
