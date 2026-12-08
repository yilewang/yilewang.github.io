"""
Toy model: one rigid rotation of a 3D cloud, seen axis by axis.

* The cloud has three main axes (its modes / principal components):
  a long one, a medium one and a short one.
* Every day the whole cloud is turned a bit further around ONE fixed axis.
  It is a rigid rotation: no stretching, nothing changes shape.
* Yet the three main axes do not move by the same amount. An axis that lies
  close to the rotation axis barely moves; an axis at right angles to it
  swings by the full angle.
* Because it is a rigid rotation, Procrustes alignment undoes it exactly.

Two cases:
    "same"       turn around the diagonal between the three axes
                 -> all three axes move by the same angle
    "different"  turn around an axis close to mode 1
                 -> mode 1 moves little, mode 3 moves a lot

Check the numbers without Manim:

    python rotation_model.py
"""
import numpy as np

P = 90                                    # points in the cloud
DAYS = 10
LENGTHS = np.array([2.0, 1.3, 0.8])       # length of the three main axes
CASES = {
    #             rotation axis (in the frame of the three modes), total turn by Day 10
    "same":      (np.array([1.0, 1.0, 1.0]), 80.0),
    "different": (np.array([np.sqrt(0.7), np.sqrt(0.3), 0.0]), 110.0),
}
SEED = 3


def rotation_about(axis, deg):
    """3x3 rotation matrix: turn by `deg` degrees around `axis`."""
    n = np.asarray(axis, float)
    n = n / np.linalg.norm(n)
    a = np.radians(deg)
    k = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
    return np.eye(3) + np.sin(a) * k + (1 - np.cos(a)) * (k @ k)


class RotationModel:
    def __init__(self, seed=SEED):
        rng = np.random.default_rng(seed)
        pts = rng.normal(size=(3, P))
        pts = pts / np.maximum(1.0, np.linalg.norm(pts, axis=0) / 1.6)   # no far outliers
        self.X1 = pts * (LENGTHS / 2.2)[:, None]        # Day-1 cloud, modes along x, y, z

    def turn_deg(self, case, day):
        """How far the whole cloud has been turned by this day."""
        return CASES[case][1] * (day - 1) / (DAYS - 1)

    def R(self, case, day):
        return rotation_about(CASES[case][0], self.turn_deg(case, day))

    def X(self, case, day):
        return self.R(case, day) @ self.X1

    def axis_angles_deg(self, case, day):
        """Angle between each main axis today and the same axis on Day 1."""
        r = self.R(case, day)
        return np.degrees(np.arccos(np.clip(np.diag(r), -1, 1)))

    def procrustes(self, case, day):
        """Best rotation Q that maps today's cloud back onto the Day-1 cloud."""
        a, _, bt = np.linalg.svd(self.X1 @ self.X(case, day).T)
        return a @ bt

    def gap(self, case, day, aligned=False):
        """Distance between today's cloud and Day 1, relative to the cloud size."""
        x = self.X(case, day)
        if aligned:
            x = self.procrustes(case, day) @ x
        return float(np.linalg.norm(x - self.X1) / np.linalg.norm(self.X1))


if __name__ == "__main__":
    m = RotationModel()
    for case in CASES:
        print(f"\ncase '{case}': total turn {CASES[case][1]:.0f} deg")
        print("day | angle of mode 1, 2, 3 from Day 1 | gap | gap after Procrustes")
        for d in (1, 4, 7, 10):
            print(f"{d:3d} | {np.round(m.axis_angles_deg(case, d), 0).tolist()} | "
                  f"{m.gap(case, d):.2f} | {m.gap(case, d, aligned=True):.2f}")
        q = m.procrustes(case, DAYS)
        print("Procrustes rotation is the exact inverse of the drift:",
              np.allclose(q @ m.R(case, DAYS), np.eye(3)))
