"""A common circle coordinate with two dyadically sampled ends, alpha=1/4.

The circle integral is exact up to float64 arithmetic. Heights y in [R,2R]
and the digital inputs are sampled. Reported SEs use independent draws
inside each height stratum. These are single-block estimates, not bounds.
Run with Python >=3.10, NumPy and assertions enabled.
"""
from dataclasses import dataclass
from fractions import Fraction
from math import pi

import numpy as np

DEFAULT = (8, 12, 16, 20)
KEYS = ("raw", "mean", "residual", "joint", "raw1", "mean1", "residual1", "joint1", "full")


@dataclass(frozen=True)
class Block:
    m: int
    B: int
    h: int
    X: int
    L: int
    inv: np.ndarray
    weight: np.ndarray
    ends: np.ndarray


def block(m):
    """Harmonic groups begin at B-1. Both ends have length L."""
    assert m >= 1
    B, h = 2 << m, 2 << (m//4)
    X = B//h
    L = 1 << min(X.bit_length()-2, 11*m//16)
    inv = np.empty(X)
    step = max(1, (1 << 18)//h)
    for j in range(0, X, step):
        labels = np.arange(B-1+j*h, B-1+min(X, j+step)*h, dtype=float)
        inv[j:j+step] = (1/labels).reshape(-1, h).mean(axis=1)
    d = np.minimum(np.arange(X)+.5, X-.5-np.arange(X))
    v = np.clip(2*d/L-.5, 0., 1.)
    # Evaluate the smaller of the two symmetric polynomial tails directly.
    s = np.minimum(v, 1-v)
    tail = s**4*(35+s*(-84+s*(70-20*s)))
    weight = np.where(v <= .5, tail, 1-tail)
    ends = np.r_[0:L, X-L:X]
    return Block(m, B, h, X, L, inv, weight, ends)


def _digits(L, rng, count=2):
    """Independent flip per (segment, depth, pair of halves, prefix).

    Once the L prefixes are all distinct the remaining tails can be
    drawn as independent uniforms. No shared address remains.
    """
    i = np.arange(L, dtype=np.int32)
    p = np.zeros((count, L), dtype=np.int32)
    for d in range(L.bit_length()-1):
        D = 1 << d
        addr = D*(i//(2*D))+p
        flips = rng.integers(2, size=(count, L//2), dtype=np.int32)
        bit = np.take_along_axis(flips, addr, axis=1) ^ ((i//D) & 1)
        p = 2*p+bit
    return (p.ravel()+rng.random(count*L))/L


def _common(length, sign, weight):
    """Integrate two unshifted sums on dist(2x,2Z), uniform on [0,1]."""
    order = np.argsort(length)
    width = np.diff(length[order], append=1.)
    jumps = sign[order]

    def integral(c):
        level = np.cumsum(c)
        # Before the first jump the level is zero, an arbitrary origin.
        return np.sum(width*level**2)-np.sum(width*level)**2

    return integral(jumps), integral(jumps*weight[order])


def _circle(length, coeff, theta):
    """Centered sum of indicators of circular arcs of the given lengths.

    Sweep the signed jumps in cyclic order. This integrates over all x,
    including arcs crossing the cut x=0, with no angular mesh.
    """
    start = (-theta-length/2) % 1
    stop = (-theta+length/2) % 1
    events = np.concatenate((start, stop))
    order = np.argsort(events)
    position = events[order]
    width = np.diff(position, append=position[0]+1)
    level = np.cumsum(np.concatenate((coeff, -coeff))[order])
    return np.sum(width*(level-np.sum(width*level))**2)


def _draw(b, y, rng):
    """Return contributions to angular variance and its first harmonic."""
    t = y*b.inv
    z = b.h*np.sqrt(np.maximum((t-1)*(t+1), 0.))
    r = z % 2
    length = np.minimum(r, 2-r)
    sign = np.where(r < 1, 1., -1.)
    raw, mean = _common(length, sign, b.weight)
    sine = np.sin(pi*r)
    raw1 = (2/pi**2)*sine.sum()**2
    mean1 = (2/pi**2)*np.sum(sine*b.weight)**2

    # For u<=w keep the angle, otherwise redistribute over the full circle.
    # Conditional on x the mean of F(z,x+theta) is exactly w*F(z,x).
    e = b.ends
    w = b.weight[e]
    u = _digits(b.L, rng)
    moved = u > w
    theta = (u[moved]-w[moved])/(1-w[moved])
    # Only endpoints enter the residual F(z,x+theta)-w*F(z,x).
    lengths = np.concatenate((length[e], length[e[moved]]))
    weights = np.concatenate((sign[e]*((~moved)-w), sign[e[moved]]))
    shifts = np.concatenate((np.zeros(len(e)), theta))
    residual = _circle(lengths, weights, shifts)
    amp = np.sum(sine[e]*((~moved)-w)) + np.sum(
        sine[e[moved]]*np.exp((2j*pi)*theta))
    residual1 = (2/pi**2)*abs(amp)**2
    # Mean and residual are orthogonal after averaging the digits.
    full = _circle(length, sign, _digits(b.X, rng, 1))
    return (raw, mean, residual, mean+residual,
            raw1, mean1, residual1, mean1+residual1, full)


def _window(b, R, strata, repeats, seed):
    rng = np.random.default_rng([seed, b.m, R])
    heights = R*(1+(np.arange(strata)[:, None]+rng.random((strata, repeats)))/strata)
    obs = np.array([_draw(b, y, rng) for y in heights.ravel()])
    obs = obs.reshape(strata, repeats, len(KEYS))
    value = obs.mean(axis=(0, 1))
    se = np.sqrt(obs.var(axis=1, ddof=1).mean(axis=0)/(strata*repeats))
    assert np.all(obs[:, :, :4] >= obs[:, :, 4:8]-1.e-7)
    return dict(B=b.B, h=b.h, X=b.X, L=b.L, R=R,
                se=dict(zip(KEYS, se.tolist())), **dict(zip(KEYS, value.tolist())))


def windows(powers=DEFAULT, strata=64, repeats=4, seed=120198):
    """Return results keyed by (m, window name) for plots.

    Entry means R=B, late R=4B, early R=X^2. 'full' is the fully
    stratified rule on X groups. 'raw' uses a single unshifted angle,
    'mean' measures the weighted conditional mean, 'residual' the centered
    digital contribution, 'joint' their sum. Suffix 1 selects harmonic one.
    Each row includes estimated sampling errors row['se'][key].
    """
    assert strata >= 1 and repeats >= 2
    out = {}
    for m in powers:
        b = block(m)
        for name, R in (("entry", b.B), ("late", 4*b.B), ("early", b.X**2)):
            out[m, name] = _window(b, R, strata, repeats, seed)
    return out


def check():
    """Small independent checks of groups, digital nets and angular sweeps."""
    rng = np.random.default_rng(198)
    for m in (3, 8, 12):
        b = block(m)
        for i in (0, b.X//2, b.X-1):
            lo = b.B-1+i*b.h
            exact = sum(Fraction(1, n) for n in range(lo, lo+b.h))/b.h
            assert abs(b.inv[i]/float(exact)-1) < 1.e-14
        assert np.all(b.weight == b.weight[::-1])
        u = _digits(b.L, rng)
        for j in range(b.L.bit_length()):
            D = 1 << j
            cells = np.floor(D*u).reshape(-1, D)
            assert np.all(np.sort(cells, axis=1) == np.arange(D))

    # Direct G counts at cell midpoints give the exact angle integral for
    # this rational example. It includes coincident events and full arcs.
    z = np.array([0., 1., 2., .25, 1.25, 2.375, 3.5])
    w = np.arange(1, 8)/8
    r = z % 2
    length = np.minimum(r, 2-r)
    sign = np.where(r < 1, 1., -1.)
    x = (np.arange(64)+.5)/64

    def centered(theta):
        a = (x[:, None]+theta) % 1
        folded = 2*np.minimum(a, 1-a)
        return sum(np.abs(2*n+folded) <= z for n in range(-3, 4))-z

    plain = centered(0)
    ref = np.mean(plain.sum(axis=1)**2), np.mean((plain @ w)**2)
    np.testing.assert_allclose(_common(length, sign, w), ref, atol=1.e-13)
    theta = rng.integers(16, size=len(z))/16
    shifted = centered(theta)
    ref = np.mean((shifted.sum(axis=1)-plain @ w)**2)
    actual = _circle(np.tile(length, 2), np.r_[sign, -w*sign],
                     np.r_[theta, np.zeros_like(theta)])
    np.testing.assert_allclose(actual, ref, atol=1.e-13)

    # Conditional digital means reduce to w*F. Choose rational w and
    # a common grid giving a multiple of 64 moved points for every row.
    u = (np.arange(512)+.25)/512  # avoid ties with the angular midpoints
    mapped = np.maximum((u[:, None]-w)/(1-w), 0)
    expected = sum(centered(t) for t in mapped)/len(u)
    np.testing.assert_allclose(expected, plain*w, atol=1.e-13)


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--powers", nargs="+", type=int, default=DEFAULT)
    parser.add_argument("--strata", type=int, default=64)
    parser.add_argument("--repeats", type=int, default=4)
    parser.add_argument("--seed", type=int, default=120198)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check:
        check()
        print("Harmonic groups, digital nets, exact circle checks and means passed.")
    rows = windows(args.powers, args.strata, args.repeats, args.seed)
    print(f"{args.strata} height strata x {args.repeats} draws, seed={args.seed}")
    print("m window R X L", *KEYS, "raw_SE joint_SE full_SE")
    for (m, name), row in rows.items():
        print(m, name, row["R"], row["X"], row["L"],
              *(f"{row[k]:.7g}" for k in KEYS),
              *(f"{row['se'][k]:.3g}" for k in ("raw", "joint", "full")))
