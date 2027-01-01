"""A finite difference network in |y-1| < 1/64, y = 1+d/G.

The frequency key is the integer d, including at intersections of grids.
All reported window energies are unweighted squared amplitudes, summed
after adding equal frequencies. The triangular measure used in the
translation test is a separate diagnostic. This is an ideal coefficient
experiment, not a finite-height spectral counting calculation.
"""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations
from math import gcd, pi, sqrt

import numpy as np


G = 10_000_019
DENOMINATORS = (11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
L = len(DENOMINATORS)
H = (G-1)//64                     # strict window, |d| <= H
R = G//128                        # triangular test, |d| < R
WIDTHS = tuple(Fraction(n, 8) for n in range(1, 9))


def unit(x):
    return np.exp(2j*pi*x)


def envelope(d):
    """D(1+d/G) with the centre value imposed after a direct check."""
    y = 1+d/G
    out = np.zeros_like(y, dtype=complex)
    for ell in range(8):
        out += (1+np.cos(2*pi*ell/8))/8*unit(y*(ell/8))
    out *= 1-unit(y/2)
    np.testing.assert_allclose(out[d == 0], 1., atol=1.e-15, rtol=0)
    out[d == 0] = 1.
    return out


def centre(d, length):
    """Average e(jd/G), j=0,...,length-1, with reduced integer phases."""
    if not 1 <= length <= G:
        raise ValueError("the centre interval must have length 1,...,G")
    a = ((length*d+G//2) % G)-G//2
    beta = np.ones_like(d, dtype=complex)
    nz = d != 0
    beta[nz] = np.expm1(2j*pi*(a[nz]/G))/(length*np.expm1(2j*pi*(d[nz]/G)))
    return beta


def power(z):
    return float(np.sum(abs(z)**2))


def neighbors():
    """Enumerate k on the left and the integer multiples on the right."""
    d = np.arange(-H, H+1, dtype=np.int64)
    D = envelope(d)
    left = np.zeros_like(D)
    right = np.zeros_like(D)
    multiplicity = np.zeros_like(d)
    divisors = np.zeros_like(d)
    separate = 0.
    for c in DENOMINATORS:
        start = (G-H+c-1)//c
        k = np.arange(start, (G+H)//c+1, dtype=np.int64)
        idx = k*c-G+H
        v = sqrt(c/(G*L))*D[idx]
        left[idx] -= v
        separate += power(v)
        selected = (G+d) % c == 0
        right[selected] += sqrt(c/(G*L))*D[selected]
        multiplicity[selected] += 1
        divisors[selected] += c
    return dict(d=d, D=D, left=left, right=right, count=multiplicity,
                divisors=divisors, separate=separate)


def triangle(data):
    """Find three distinct single-source offsets, with d1+d2=d3."""
    count = data["count"][H:]
    sources = data["divisors"][H:]
    singles = np.flatnonzero(count == 1)
    for z in singles:
        for x in singles[singles*2 < z]:
            ids = np.array([x, z-x, z])
            if min(count[ids]) == 1 and max(count[ids]) == 1:
                cs = sources[ids]
                if len(set(cs)) == 3:
                    return tuple(zip(ids.tolist(), cs.tolist(), ((G+ids)//cs).tolist()))
    raise ValueError("no triple found")


def window(data, w):
    length = int(G*w)
    d, D = data["d"], data["D"]
    merged = data["left"]+data["right"]+D*centre(d, length)
    merged[H] -= 1
    expected = G/length-1
    # Complete unmodulated period by Parseval, then bound |d| > H by
    # |beta(d)| <= G/(2 F |d|). Inside, combine +/-d before estimating
    # |D|^2 via its second derivative. Its Fourier weights have l1 <= 4
    # and all frequencies lie in [-11/8,11/8].
    curvature = 4*(2*pi*11/8)**2
    bound = (G**2/(2*H)+curvature*H/4)/length**2
    return dict(F=length, centre=abs(merged[H])**2, energy=power(merged),
                period=expected, bound=bound, sample=merged[H-16:H+17].copy())


def fejer(x):
    reduced = (x+.5) % 1-.5
    return (np.sinc(R*reduced)/np.sinc(reduced))**2


def gram(data, verify=False):
    """Uniform bound and actual alias samples, independent of window energy."""
    # The nonzero aliases r/C are separated on the circle by >= 1/Q.
    # Except for the nearest, the j-th nearest distance is >= (j-1)/(2Q).
    # K_R(u) <= min(1,1/(4 R^2 ||u||^2)).
    Q = max(a*b for a, b in combinations(DENOMINATORS, 2))
    bound = (1+(pi*Q/R)**2/6)/L
    aliases = [(r, c) for c in DENOMINATORS for r in range(1, c)]
    u = np.array([r/c for r, c in aliases])
    phases = unit(np.array([(G*r % c)/c for r, c in aliases]))
    t = np.r_[0., -u, 1/(3*R), 1/7, 1/sqrt(2)]
    error = np.sum(fejer(t[:, None]+u)*phases, axis=1)/L
    chosen = np.abs(data["d"]) < R
    d = data["d"][chosen]
    full = (1-abs(d)/R)/R
    nu = full*data["divisors"][chosen]/L
    if verify:
        assert nu[R-1] == 0 and abs(full.sum()-1) < 1.e-14
        assert max(abs(error)) <= bound
        for j in (0, 1, 17, np.argmax(abs(error)), -3, -2, -1):
            direct = np.sum((nu-full)*unit((t[j]*d) % 1))
            assert abs(direct-error[j]) < 3.e-12
        # A centre-preserving m-point multiplier with l1 norm B has
        # triangular energy >= 1/m by the rank/trace inequality. Replacing
        # the full triangle by nu costs at most B^2 * bound.
        for m in (1, 2, 3, 5, 8):
            v = np.arange(m)/m
            a = np.full(m, 1/m)+.05j*(np.arange(m)-(m-1)/2)
            assert abs(a.sum()-1) < 1.e-14
            p = sum(aj*unit((tj*d) % 1) for aj, tj in zip(a, v))
            assert np.sum(full*abs(p)**2) >= 1/m-1.e-12
            assert np.sum(nu*abs(p)**2) >= 1/m-bound*abs(a).sum()**2-1.e-12
    return dict(mass=float(nu.sum()), bound=bound, sampled=float(max(abs(error))))


def check(data, rows):
    assert all(gcd(a, b) == 1 for a, b in combinations((G,)+DENOMINATORS, 2))
    d = data["d"]
    assert H*64 < G <= (H+1)*64
    assert not data["count"][H] and data["count"].max() > 1
    np.testing.assert_array_equal(data["left"], -data["right"])
    assert power(data["left"]) > data["separate"] > 0
    triple = triangle(data)
    assert triple[0][0]+triple[1][0] == triple[2][0]
    for offset, c, k in triple:
        assert offset == k*c-G and data["count"][offset+H] == 1
    for length in (1, 17, 257):
        test = d[::5000]
        direct = np.mean(unit((test[:, None]*np.arange(length) % G)/G), axis=1)
        np.testing.assert_allclose(centre(test, length), direct, rtol=0, atol=2.e-15)
    for row in rows.values():
        assert row["centre"] == 0
        assert abs(row["energy"]-row["period"]) <= row["bound"]
    assert rows[Fraction(1)]["energy"] == 0


def compute(verify=False):
    data = neighbors()
    rows = {w: window(data, w) for w in WIDTHS}
    stats = gram(data, verify)
    if verify:
        check(data, rows)
    return data, rows, stats


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    data, rows, stats = compute(args.check)
    print("G, H, R, L", G, H, R, L)
    print("d, C, k", triangle(data))
    print("waves, distinct, multiple", data["count"].sum(),
          np.count_nonzero(data["count"]), np.count_nonzero(data["count"] > 1))
    print("energy before merging, left, right, combined", data["separate"],
          power(data["left"]), power(data["right"]), power(data["left"]+data["right"]))
    print("w F centre window G/F-1 deviation bound")
    for w, row in rows.items():
        print(w, row["F"], row["centre"], row["energy"], row["period"],
              row["energy"]-row["period"], row["bound"])
    print("triangular test", stats)
    if args.check:
        print("Checks passed.")
