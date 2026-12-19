"""
A tiny toy model of representational drift.

* An animal runs laps on a circular track. Position = an angle (0-360 deg).
* Each neuron has a bump-shaped tuning curve: it fires around one preferred
  position.
* From day to day the preferred position wanders, and the neuron's strength
  goes up and down (some neurons fall silent, new ones switch on).

Everything is plain numpy so the numbers can be checked without Manim:

    python drift_model.py
"""
import numpy as np

N_START = 48          # neurons that are tuned on Day 1
N_NEW = 10            # neurons that are silent on Day 1 and may switch on later
N = N_START + N_NEW   # total neurons
P = 72                # number of track positions (5 degrees each)
DAYS = 10

KAPPA = 5.0           # sharpness of the tuning bumps
GAIN_STEP = 1.0       # how much a neuron's strength wanders per day
PREF_STEP = 0.42      # how far (radians) a preferred position moves per day

SEED = 47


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
            latent[d] = 0.25 + 0.80 * (latent[d - 1] - 0.25) + rng.normal(0, GAIN_STEP, N)
        self.gain = 1 / (1 + np.exp(-2.2 * latent))

    # day `t` is continuous: 1.0 = Day 1, 1.5 = half way to Day 2, ...
    def _interp(self, arr, t):
        t = float(np.clip(t, 1, DAYS))
        d = min(int(np.floor(t)) - 1, DAYS - 2)
        f = _smoothstep(t - 1 - d)
        return (1 - f) * arr[d] + f * arr[d + 1]

    def activity(self, t):
        """Tuning curves of all neurons on day `t`, shape (N, P), values 0-1."""
        pref = self._interp(self.pref, t)[:, None]
        gain = self._interp(self.gain, t)[:, None]
        return gain * np.exp(KAPPA * (np.cos(self.theta[None] - pref) - 1))

    def peak_deg(self, day, i):
        return float(np.degrees(self.theta[np.argmax(self.activity(day)[i])]))

    def order_by_day(self, day, min_gain=0.3):
        """Row order when the same neurons are re-sorted by today's firing.
        Neurons that are (almost) silent today go to the bottom."""
        x = self.activity(day)
        active = self.gain[day - 1] >= min_gain
        peaks = np.argmax(x, axis=1)
        on = [i for i in np.argsort(peaks, kind="stable") if active[i]]
        off = [i for i in range(N) if not active[i]]
        return np.array(on + off)


FOLLOW = 22           # straight track: the neuron whose tuning curve is shown first
WIDTH = 0.42          # straight track: width of a tuning bump (track length = 2 * pi)
SPREAD = 1.5          # straight track: how much further bumps wander than on the circle


class LinearDriftModel(DriftModel):
    """Same drift as DriftModel, but on a straight track (no wrap-around)."""

    def __init__(self, seed=SEED):
        super().__init__(seed)
        length = 2 * np.pi
        walk = SPREAD * (self.pref - self.pref[0])
        start = np.concatenate([np.linspace(0.06, 0.94, N_START) * length,
                                self.pref[0, N_START:]])
        p = np.abs(start + walk) % (2 * length)          # bounce off both ends
        self.pref = np.where(p > length, 2 * length - p, p)
        self.theta = np.linspace(0, length, P)

    def activity(self, t):
        pref = self._interp(self.pref, t)[:, None]
        gain = self._interp(self.gain, t)[:, None]
        return gain * np.exp(-(self.theta[None] - pref) ** 2 / (2 * WIDTH ** 2))


if __name__ == "__main__":
    m = DriftModel()
    x1, x10 = m.activity(1), m.activity(DAYS)
    r = [np.corrcoef(x1[i], x10[i])[0, 1] for i in range(N_START)]
    print("median tuning-curve correlation Day1 vs Day10:", round(float(np.median(r)), 2))
    print("active neurons per day:", (m.gain > 0.3).sum(axis=1))
