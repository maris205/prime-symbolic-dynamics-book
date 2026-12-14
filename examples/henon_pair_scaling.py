"""Uniform CRT translates of odd sieve wheels, at H = round(1/rho^2).

The input is one independent uniform forbidden residue per odd prime per
sample, including the padding. No Poisson or independent-site simulation.
Both Hénon phases at u=1 are computed from the resulting mask. All reported
comparisons are floating-point sample statistics, not rigorous enclosures.

Run under Python 3.10+ with NumPy. The scalar cross-check uses the sibling
henon_sieve_local.py. Run without -O to keep the checks.
"""

from dataclasses import dataclass
from math import fsum, gcd, isqrt, prod

import numpy as np

from henon_sieve_local import log_steps


SEED = 20261214
DEPTHS = (19, 199, 1999, 19997)
SAMPLES = 16384
ROUNDS = 48
PAD = ROUNDS//2 + 2
BATCH = 128
# Midpoints of the eight u=1 interval enclosures in section 11.10.
K = np.array([-.246228663345353, .061399883896295, .0018788298092825,
              .000051796549992, .000001308894944, .000000031383305,
              .000000000726845, .000000000016425])
C2 = .6601618158468696


def primes(z):
    return [p for p in range(3, z+1, 2) if all(p % q for q in range(3, isqrt(p)+1, 2))]


SIGMA = C2*np.array([prod((q-1)/(q-2) for q in primes(d) if d % q == 0)
                     for d in range(1, len(K)+1)])
LIMIT2 = float(np.sum(SIGMA*K**2))


def limit8(t):
    """Eight-term reference at tau=1, without any finite-z adjustment."""
    return np.exp(np.sum(SIGMA*(np.cos(np.asarray(t)[..., None]*K)-1), axis=-1))


def crt_mask(qs, H):
    """Column zero is the left edge of the padded word, not the observed window."""
    z = qs[-1]
    rng = np.random.Generator(np.random.PCG64([SEED, z]))
    width = H+2*PAD
    # One sentinel column receives indices past the right endpoint.
    out = np.ones((SAMPLES, width+1), dtype=bool)
    rows = np.arange(SAMPLES)
    first = []
    for q in qs:
        bad = rng.integers(q, size=SAMPLES, dtype=np.int64)
        first.append(int(bad[0]))
        for start in range(0, width, q):
            out[rows, np.minimum(start+bad, width)] = False
    # Independently check the first row by residue tests. On the smallest
    # wheel also recover an integer shift via CRT and check ordinary gcd.
    for i in range(width):
        assert out[0, i] == all(i % q != b for q, b in zip(qs, first))
    if z == DEPTHS[0]:
        M = prod(qs)
        a = sum((q//2-b)*(M//q)*pow(M//q, -1, q) for q, b in zip(qs, first)) % M
        assert all(out[0, i] == (gcd(2*(a+i)+1, M) == 1) for i in range(width))
    return out[:, :width]


def phases(bits):
    """Fix the phase before the first padded group. A change negates both sums."""
    e = np.ones(bits.shape, dtype=np.int8)
    np.cumprod(1-2*bits[:, :-1], axis=1, dtype=np.int8, out=e[:, 1:])
    return e


def logs(bits, e):
    """Synchronous Jacobi iteration. Each round discards one raw step per side."""
    n, width = bits.shape
    raw = np.empty((n, 2*width), dtype=np.int8)
    raw[:, ::2] = np.where(bits, e, -1)
    raw[:, 1::2] = np.where(bits, -e, -1)
    c = np.full(raw.shape, 6.0)
    c[:, 2::2] -= .1 * (bits[:, :-1] & bits[:, 1:])
    y = .5 * raw
    r = np.zeros_like(y)
    for _ in range(ROUNDS):
        new_r = 1 / (-2*c[:, :-2]*y[:, :-2] - r[:, :-2])
        c, raw = c[:, 1:-1], raw[:, 1:-1]
        y = raw*np.sqrt((1 - y[:, :-2] - y[:, 2:])/c)
        r = new_r
    edge = 2*PAD - ROUNDS
    assert edge >= 2  # The coefficient at the first padded group is never needed.
    g = (-2*c*y - r)[:, edge:-edge]
    assert np.min(np.abs(g)) >= 44/15
    return np.log(np.abs(g))


def geometric(bits, e):
    """Sum over the central 2H raw steps. Half the difference, no division by H."""
    x = np.empty(len(bits))
    for i in range(0, len(bits), BATCH):
        b, a = bits[i:i+BATCH], e[i:i+BATCH]
        delta = logs(b, a) - logs(b, -a)
        assert delta.shape[1] == 2*(b.shape[1]-2*PAD)
        x[i:i+len(b)] = .5*np.sum(delta, axis=1)
    # Independent scalar code pads the word with O and closes it cyclically.
    # No central output at this depth can see the seam.
    for i in (0, len(bits)//2, len(bits)-1):
        word = tuple(map(int, bits[i])) + (0,)
        plus, minus = (log_steps(word, s, ROUNDS) for s in (1, -1))
        ref = .5*fsum(plus[j]-minus[j] for j in range(2*PAD, 2*(len(word)-1-PAD)))
        assert abs(x[i]-ref) < 2e-12
    return x


def gap_sum(bits, e):
    """Use only consecutive survivors with both endpoints in the observed window."""
    row, col = np.nonzero(bits)
    d = np.diff(col)
    good = (row[1:] == row[:-1]) & (d <= len(K))
    r, i = row[:-1][good], col[:-1][good]
    return np.bincount(r, weights=e[r, i]*K[d[good]-1], minlength=len(bits))


def stats(values):
    """Empirical mean and Monte Carlo standard error for independent shifts."""
    return float(np.mean(values)), float(np.std(values, ddof=1)/np.sqrt(len(values)))


@dataclass
class Sample:
    z: int
    rho: float
    H: int
    x: np.ndarray
    gaps: np.ndarray

    def cosine(self, t):
        return stats(np.cos(t*self.x))


def sample(z):
    qs = primes(z)
    assert qs[-1] == z
    rho = prod(1-1/q for q in qs)
    H = round(rho**-2)
    bits = crt_mask(qs, H)
    e = phases(bits)
    window = bits[:, PAD:-PAD]
    # Independent exact first moments for the finite CRT sampling law.
    for counts, expected in [
        (window.sum(axis=1), H*rho),
        ((window[:, :-1] & window[:, 1:]).sum(axis=1), (H-1)*prod(1-2/q for q in qs)),
    ]:
        mean, se = stats(counts)
        assert abs(mean-expected) < 6*se
    x = geometric(bits, e)
    gaps = gap_sum(window, e[:, PAD:-PAD])
    return Sample(z, rho, H, x, gaps)


def main():
    print(f"seed={SEED} per depth N={SAMPLES}, rounds={ROUNDS}, pad={PAD}")
    print("    z   rho      H    H*rho^2    X^2 (SE)              gap8^2 (SE)           mean|X-gap8|   cos(6X) (SE)          cos(12X) (SE)")
    for z in DEPTHS:
        s = sample(z)
        print(f"{z:5d} {s.rho:.6f} {s.H:3d}  {s.H*s.rho**2:.6f}   "
              f"{stats(s.x**2)[0]:.7f} ({stats(s.x**2)[1]:.7f})   "
              f"{stats(s.gaps**2)[0]:.7f} ({stats(s.gaps**2)[1]:.7f})   "
              f"{np.mean(np.abs(s.x-s.gaps)):.7f}    "
              f"{s.cosine(6)[0]:.7f} ({s.cosine(6)[1]:.7f})   "
              f"{s.cosine(12)[0]:.7f} ({s.cosine(12)[1]:.7f})")
    print(f"Eight-term reference: second moment {LIMIT2:.8f}, "
          f"cos(6X) {limit8(6):.8f}, cos(12X) {limit8(12):.8f}")


if __name__ == "__main__":
    main()
