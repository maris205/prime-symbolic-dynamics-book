"""Finite sector colouring, arc discrepancies and a two-sided column DFT.

The proxy H^2 sum_{j>=1} w_j/j^2 is evaluated over *all* positive integers
by pairing opposite nonzero residues.  It is not an actual height-cone norm.
The 16-column example below tests factorisation independently of this proxy.
"""
from argparse import ArgumentParser
from fractions import Fraction
from math import gcd, pi

import numpy as np


C, D = 1009, 3
H = D * C
COLORS = (1, 2, 5, 7, 11, 17, 23, 37)


def labels(count, runs=False):
    """Keep exactly the same colour counts when moving to contiguous runs."""
    c = np.arange(H) % count
    return np.sort(c) if runs else c


def masks(c):
    """Rows are residues, columns are colours.  DFT uses a negative sign."""
    indicators = np.eye(c.max() + 1)[c]
    # Centring changes only residue zero.  This makes the one-colour case exact.
    p = indicators.mean(axis=0)
    z = np.fft.fft(indicators - p, axis=0) / len(c)
    z[0] = p
    return z


def costs(c):
    h = len(c)
    w = np.sum(abs(masks(c)) ** 2, axis=1)
    j = np.arange(1, h)
    s = np.sin(pi * np.minimum(j, h - j) / h)
    # Each entry is the average of the two opposite residue-class costs.
    pair = (pi**2 / 2) * w[1:] / s**2
    integer = (pi**2 / 6) * w[0] + pair[j % C == 0].sum()
    fractional = pair[j % C != 0].sum()
    return dict(w0=w[0], I=integer, F=fractional, B=integer + fractional)


def prefix(c):
    """H times the centred prefix counts at the H cyclic starting points."""
    h = len(c)
    delta = np.eye(c.max() + 1, dtype=np.int64)[c]
    counts = delta.sum(axis=0)
    before = delta.cumsum(axis=0) - delta
    return h * before - np.arange(h, dtype=np.int64)[:, None] * counts


def arc_mean(c):
    """Exact average of D_t over lengths 0,...,H-1, independent of any FFT.

    For uniform start s and length t, s and s+t mod H are independent.
    Average squared distances of the prefixes equal twice their variance.
    Convert to Python integers before products that could overflow int64.
    """
    h = len(c)
    a = prefix(c)
    total = h * int(np.sum(a * a)) - sum(int(n)**2 for n in a.sum(axis=0))
    return Fraction(2 * total, h**4)


def arc_curve(c):
    """Mean squared discrepancy at every arc length, via prefix correlations."""
    h = len(c)
    a = prefix(c) / h
    power = np.sum(abs(np.fft.fft(a, axis=0)) ** 2, axis=1)
    corr = np.fft.ifft(power).real / h
    return 2 * (corr[0] - corr)


def integer_over_pi2(c):
    """Independent exact check by the Fourier series of B_2 on d residues."""
    h = len(c)
    d = h // C
    hist = np.zeros((c.max() + 1, d), dtype=np.int64)
    np.add.at(hist, (c, np.arange(h) % d), 1)
    total = 0
    for u in range(d):
        pairs = int(np.sum(hist * np.roll(hist, u, axis=1)))
        total += pairs * (6 * u*u - 6 * d*u + d*d)
    return Fraction(total, 6 * h*h)


def bases(count):
    """Each colour reuses one 16-column angle table in all its sectors.

    Columns v and v+8 are antipodal in space.  On four pairs the angles
    coincide, so those pairs vanish at j=H for every colour and angle sign.
    The other four pairs give the same nonzero target for both signs.
    """
    x = (np.arange(16) + .5) / 16
    eta = np.empty((count, 16))
    eta[:, [0, 1, 14, 15]] = 0
    eta[:, [6, 7, 8, 9]] = .5
    u = np.arange(count)[:, None]
    v = np.arange(2, 6)
    eta[:, v] = eta[:, v + 8] = ((u + 1) * (v + 1) % 43) / 43
    return x, eta


def wave(t):
    return np.exp(2j * pi * t)


def column_test(c):
    """Compare the physical position sum and the colour-factorised sum."""
    h = len(c)
    x, eta = bases(c.max() + 1)
    pos = (np.arange(h)[:, None] + x) / h
    z = masks(c)
    target = (np.cos(pi/16) + np.cos(3*pi/16)) / 4
    error = target_error = 0.
    for k in (1, -1, 2, -2):
        physical = wave(k * eta[c])
        for j in (1, h // len(eta), C, 2*C, h, h+1, 2*h-1):
            direct = np.mean(physical * wave(-j * pos))
            local = wave(k * eta - (j/h) * x).mean(axis=1)
            factored = z[j % h] @ local
            error = max(error, abs(direct - factored))
            if abs(k) == 1 and j == h:
                target_error = max(target_error, abs(direct - target))
    return error, target_error


def compute():
    rows = []
    for count in COLORS:
        c, runs = labels(count), labels(count, True)
        rows.append(dict(count=count, **costs(c), mean=float(arc_mean(c)),
                         runs=costs(runs)["B"]))
    return rows


def check(rows):
    max_cost = max_column = max_target = 0.
    for row in rows:
        count = row["count"]
        assert gcd(count, H) == 1
        for runs in (False, True):
            c = labels(count, runs)
            z = masks(c)
            assert abs(np.sum(abs(z)**2) - 1) < 2.e-13
            data = costs(c)
            exact_zero = Fraction(sum(int(n)**2 for n in np.bincount(c)), H*H)
            exact_total = exact_zero/6 + arc_mean(c)
            exact_integer = integer_over_pi2(c)
            for key, value in (("B", exact_total), ("I", exact_integer),
                               ("F", exact_total - exact_integer)):
                ref = pi**2 * float(value)
                max_cost = max(max_cost, abs(data[key] - ref) / max(1., ref))
            # Direct counts from physical sectors, independent of prefix FFTs.
            curve = arc_curve(c)
            indicators = np.eye(count)[c]
            cumulative = np.vstack((np.zeros(count), np.tile(indicators, (2, 1)))).cumsum(0)
            for t in (0, 1, count, C, H//2, H-1):
                arcs = cumulative[t:t+H] - cumulative[:H]
                direct = np.mean(np.sum((arcs - (t/H)*np.bincount(c))**2, axis=1))
                assert abs(curve[t] - direct) < 2.e-9
            assert abs(curve.mean() - float(arc_mean(c))) < 2.e-9
            err, err_target = column_test(c)
            max_column = max(max_column, err)
            max_target = max(max_target, err_target)
    assert rows[0]["F"] == 0 and all(row["F"] > 0 for row in rows[1:])
    assert max_cost < 2.e-12 and max(max_column, max_target) < 3.e-12
    print("Max cost error / max(1, reference):", max_cost)
    print("Max direct/factored DFT error:", max_column)
    print("Z(+/-1,H) target and max error:",
          (np.cos(pi/16) + np.cos(3*pi/16))/4, max_target)
    print("Checks passed.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    rows = compute()
    print("C d H:", C, D, H)
    print("L  w0  I  F  B  mean_arc_discrepancy  B_contiguous")
    for row in rows:
        print(row["count"], *(f"{row[key]:.10f}" for key in
                              ("w0", "I", "F", "B", "mean", "runs")))
    if args.check:
        check(rows)
