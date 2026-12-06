"""
A tiny toy model of representational drift.

Story the model tells
---------------------
* An animal runs laps on a circular track. Position = an angle (0-360 deg).
* Each neuron has a bump-shaped tuning curve: it fires around one preferred
  position. From day to day the preferred position wanders, and the neuron's
  strength goes up and down (some neurons fall silent, new ones switch on).
* A downstream "readout" listens to all neurons through FIXED weights `W`
  (they never change after Day 1) and reports where the animal is.
* The drift is only allowed in directions the readout cannot "see"
  (the null space of `W`). So the neurons change a lot, yet the readout
  gives the same answer every day.

Everything is plain numpy so the numbers can be checked without Manim:

    python drift_model.py
"""
import numpy as np

N_START = 48          # neurons that are tuned on Day 1
N_NEW = 10            # neurons that are silent on Day 1 and switch on later
N = N_START + N_NEW   # total neurons
P = 72                # number of track positions (5 degrees each)
DAYS = 10
N_TRIALS = 36         # dots shown in the readout plot

KAPPA = 5.0           # sharpness of the tuning bumps
BASELINE = 0.40       # background firing of every neuron
PREF_STEP = 0.42      # how far (radians) a preferred position moves per day
READOUT_RADIUS = 0.35 # size of the pattern the readout listens to
READOUT_NOISE = 0.03  # trial-to-trial noise in the readout

# Seed and neuron picked (by `python drift_model.py --search`) so that the
# neuron we follow is a clear example: strong at first, moves, then goes quiet.
SEED = 47
FOLLOW = 22


def _smoothstep(x):
    return x * x * (3 - 2 * x)


class DriftModel:
    def __init__(self, seed=SEED):
        rng = np.random.default_rng(seed)
        self.theta = np.linspace(0, 2 * np.pi, P, endpoint=False)

        # --- preferred position of each neuron on each day (random walk) ---
        pref0 = np.concatenate([
            np.linspace(0, 2 * np.pi, N_START, endpoint=False),
            rng.uniform(0, 2 * np.pi, N_NEW),
        ])
        steps = rng.normal(0, PREF_STEP, (DAYS - 1, N))
        self.pref = np.vstack([pref0, pref0 + np.cumsum(steps, axis=0)])

        # --- strength ("gain") of each neuron on each day, between 0 and 1 ---
        latent = np.zeros((DAYS, N))
        latent[0, :N_START] = rng.uniform(1.6, 2.6, N_START)   # on
        latent[0, N_START:] = -3.0                             # off
        for d in range(1, DAYS):
            latent[d] = 0.25 + 0.80 * (latent[d - 1] - 0.25) + rng.normal(0, 1.0, N)
        self.gain = 1 / (1 + np.exp(-2.2 * latent))

        # --- fixed readout weights: 2 output numbers (x, y on the track) ---
        q, _ = np.linalg.qr(rng.normal(size=(N, 2)))
        self.W = q.T                                          # shape (2, N)
        self.target = READOUT_RADIUS * np.vstack([np.cos(self.theta), np.sin(self.theta)])

        # --- readout noise for the scatter plot, one set per day ---
        self.trial_idx = np.arange(0, P, P // N_TRIALS)
        self.noise = rng.normal(0, READOUT_NOISE, (DAYS, N_TRIALS, 2))

    # day `t` is continuous: 1.0 = Day 1, 1.5 = half way to Day 2, ...
    def _interp(self, arr, t):
        t = float(np.clip(t, 1, DAYS))
        d = min(int(np.floor(t)) - 1, DAYS - 2)
        f = _smoothstep(t - 1 - d)
        return (1 - f) * arr[d] + f * arr[d + 1]

    def bumps(self, t):
        """Raw tuning curves before the readout constraint, shape (N, P)."""
        pref = self._interp(self.pref, t)[:, None]
        gain = self._interp(self.gain, t)[:, None]
        return BASELINE + gain * np.exp(KAPPA * (np.cos(self.theta[None] - pref) - 1))

    def activity(self, t):
        """Population activity, shape (N, P). The part of it that the readout
        sees is pinned to the same pattern on every day."""
        b = self.bumps(t)
        return b + self.W.T @ (self.target - self.W @ b)

    def readout(self, t):
        """What the fixed readout reports for every track position (2, P)."""
        return self.W @ self.activity(t)

    def decoded_trials(self, t):
        """True and decoded angle (radians) for the noisy example trials."""
        true = self.theta[self.trial_idx]
        out = self.readout(t)[:, self.trial_idx].T + self._interp(self.noise, t)
        dec = np.arctan2(out[:, 1], out[:, 0])
        err = np.angle(np.exp(1j * (dec - true)))
        return true, err

    def mean_error_deg(self, day):
        _, err = self.decoded_trials(day)
        return float(np.degrees(np.mean(np.abs(err))))

    def peak_deg(self, day, i):
        return float(np.degrees(self.theta[np.argmax(self.activity(day)[i])]))

    def order_day1(self):
        """Row order of the heat map: sorted by Day-1 position, late joiners last."""
        return np.arange(N)

    def order_by_day(self, day, min_gain=0.3):
        """Row order when the same neurons are re-sorted by today's firing."""
        x = self.activity(day)
        active = self.gain[day - 1] >= min_gain
        peaks = np.argmax(x, axis=1)
        on = [i for i in np.argsort(peaks, kind="stable") if active[i]]
        off = [i for i in range(N) if not active[i]]
        return np.array(on + off)

    def hidden_height(self, t):
        """Change since Day 1 along one direction the readout is blind to.
        Used as the up/down axis of the 3D geometry view. Shape (P,)."""
        if not hasattr(self, "_u"):
            diffs = np.hstack([self.activity(d) - self.activity(1)
                               for d in range(2, DAYS + 1)])
            u, _, _ = np.linalg.svd(diffs, full_matrices=False)
            self._u = u[:, 0]
            zs = [self._u @ (self.activity(d) - self.activity(1))
                  for d in range(1, DAYS + 1)]
            self._zscale = np.max(np.abs(zs))
        return self._u @ (self.activity(t) - self.activity(1)) / self._zscale


def _search():
    best = []
    for seed in range(200):
        m = DriftModel(seed)
        for i in range(N_START):
            g = m.gain[:, i]
            shift = np.degrees(np.abs(np.angle(np.exp(1j * (m.pref[4, i] - m.pref[0, i])))))
            if g[:6].min() > 0.75 and shift > 80 and g[8:].max() < 0.12 and 60 < np.degrees(m.pref[0, i]) < 200:
                best.append((seed, i, round(shift)))
    print(best[:20])


if __name__ == "__main__":
    import sys
    if "--search" in sys.argv:
        _search()
        sys.exit()
    m = DriftModel()
    x1, x10 = m.activity(1), m.activity(DAYS)
    print("readout change Day1 -> Day10 (should be ~0):",
          np.abs(m.readout(1) - m.readout(DAYS)).max())
    r = [np.corrcoef(x1[i], x10[i])[0, 1] for i in range(N)]
    print("median tuning-curve correlation Day1 vs Day10:", round(float(np.median(r)), 2))
    print("activity range:", round(float(min(m.activity(d).min() for d in range(1, 11))), 2),
          round(float(max(m.activity(d).max() for d in range(1, 11))), 2))
    print("active neurons per day:", (m.gain > 0.3).sum(axis=1))
    print("mean decoding error per day (deg):",
          [round(m.mean_error_deg(d), 1) for d in range(1, DAYS + 1)])
    print("followed neuron", FOLLOW, "gain:", np.round(m.gain[:, FOLLOW], 2))
    print("followed neuron peak (deg):", [round(m.peak_deg(d, FOLLOW)) for d in range(1, DAYS + 1)])
