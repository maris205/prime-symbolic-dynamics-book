"""Six resonant groups, alpha=1/4, nu=1, harmonic group speeds.

The common angle is integrated analytically, without a Fourier cutoff.
For r<=17 the height integral uses midpoint quadrature. Larger r use
a separated slow term with an explicit integration error (see _window).
Run under Python >=3.10 with NumPy and assertions enabled.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, sqrt

import numpy as np


S = (15, 5, 5, 3, 1, 1)
K = tuple(15//s for s in S)
PLAIN = (0, 5, 5, 3, 1, 1)
BEST = (0, 5, 15, 3, 5, 17)
PAIRS = tuple(combinations(range(6), 2))


def bern(x):
    """Periodic B_2, exact on rational input."""
    t = x % 1
    return t*(t-1) + (F(1, 6) if isinstance(x, F) else 1/6)


def pair(i, j, b):
    g = gcd(S[i], S[j])
    a, c = S[j]//g, S[i]//g
    return a, c, F(a*b[i]-c*b[j], 30) % 1


def limit(b):
    """Window variance, units in which six independent groups tend to 1."""
    value = F(1)
    for i, j in PAIRS:
        a, c, x = pair(i, j, b)
        value += 2*bern(x)/(a*c)
    return value


def slot_limit(b):
    """Independent exact evaluation using the jumps on the 30-point grid."""
    counts = [sum((s*j+t) % 30 == 0 for s, t in zip(S, b)) for j in range(30)]
    assert counts[::2] == [1]*15 and sum(counts) == 30
    cumulative = []
    d = 0
    for count in counts[1::2]:
        d += count-1
        cumulative.append(d)
    assert d == 0
    mean = F(sum(cumulative), 15)
    return F(1, 6)+F(2, 15)*sum((x-mean)**2 for x in cumulative)


def census():
    """All labelled branches k_i*b_i/15 odd (except the root b_0=0)."""
    hist = {}
    choices = [range(s, 30, 2*s) for s in S[1:]]
    for tail in product(*choices):
        b = (0, *tail)
        v = limit(b)
        assert v == slot_limit(b)
        hist[v] = hist.get(v, 0)+1
    assert sum(hist.values()) == 10125
    assert min(hist) == limit(BEST) == F(13, 30)
    assert limit(PLAIN) == F(61, 30)
    return dict(sorted(hist.items()))


def direct_check():
    """Count spectrum lines in every exact interval of a small rational case."""
    z = tuple(map(F, ("5/6", "11/9", "5/2", "8/5", "0", "13/7")))
    for b in (PLAIN, BEST, (1, 5, 12, 11, 13, 23)):
        edges = {F(0), F(1)}
        for s, t, y in zip(S, b, z):
            for l in range(-20, 21):
                for sign in (-1, 1):
                    u = (sign*y-2*l-F(t, 15))/(2*s)
                    if 0 < u < 1:
                        edges.add(u)
        edges = sorted(edges)
        mean = var = F(0)
        for left, right in zip(edges, edges[1:]):
            u = (left+right)/2
            count = 0
            for s, t, y in zip(S, b, z):
                w = (2*s*u+F(t, 15)) % 2
                w = min(w, 2-w)
                count += sum(abs(2*l+w) <= y for l in range(-3, 4))
            mean += (right-left)*count
            var += (right-left)*(count-sum(z))**2
        expected = sum((v % 1)*(1-v % 1) for v in z)
        for i, j in PAIRS:
            a, c, x = pair(i, j, b)
            for sign, other in product((-1, 1), repeat=2):
                expected += sign*other*bern(x+(sign*a*z[i]-other*c*z[j])/2)/(a*c)
        assert mean == sum(z) and var == expected


def speeds(r):
    """Return n and six (h, linear carrier, small correction) triples.

    The speed labels are the h successive integers starting at h*m_k-1.
    Write R*sum(1/p) = R/(m_k+1/2) + R*sum((center-p)/(p*center)).
    Keeping the correction separate avoids subtracting large carriers.
    """
    assert 5 <= r <= 53 and r % 3 == 2
    N = 1 << r
    n = (32*N+24)//25
    assert 5*N/4 <= n+.5 < 4*N/3
    rows = []
    for k, expected in ((1, 1), (3, 2), (5, 1), (15, 2)):
        m_k = k*n+(k-1)//2
        index = m_k.bit_length()-1
        blocks = [m for m in range(2*index+1) if m-m//4 == index]
        assert len(blocks) == expected
        for m in blocks:
            h = 2 << (m//4)
            center = float(h*m_k+h//2)
            offset = np.arange(h, dtype=float)-(h//2+1)
            shift = (float(N*N)/center)*np.sum(-offset/(center+offset))
            rows.append((h, float(N*N)/(m_k+.5), shift))
    return n, np.asarray(rows)


def _window(r, samples, separated):
    n, rows = speeds(r)
    h, carrier, shift = rows.T
    slope = carrier+shift
    t = 1+(np.arange(samples)+.5)/samples
    linear = slope[:, None]*t
    z = np.sqrt(np.maximum(0., (linear-h[:, None])*(linear+h[:, None])))
    if separated:
        assert np.all(slope > h)
        # z_i = carrier_i*t + small_i, and a*carrier_i = c*carrier_j.
        small = shift[:, None]*t - h[:, None]**2/(linear+z)
        root = np.sqrt((slope-h)*(slope+h))
        derivative = np.abs(shift) + slope*h*h/(root*(slope+root))
        # B_2 has a periodic primitive bounded by 1/(36 sqrt(3)).
        # A phase with decreasing derivative >=L thus costs <=C/L.
        C = 1/(18*sqrt(3))
        bound = float(C*np.sum(1/slope))
        ind = 1.
    else:
        frac = z % 1
        ind = float((frac*(1-frac)).sum(axis=0).mean())
        bound = None
    out = dict(n=n, ind=ind, plain=ind, best=ind)
    for i, j in PAIRS:
        a, c, _ = pair(i, j, BEST)
        if separated:
            diff = (a*small[i]-c*small[j])/2
            # Each omitted sum phase has derivative >= (a*L_i+c*L_j)/2.
            # Each retained difference has |derivative| <= slow. Periodic
            # B_2 is 1-Lipschitz, so midpoint error <= slow/(4*samples).
            slow = (a*derivative[i]+c*derivative[j])/2
            bound += 2/(a*c)*(2*C/(a*slope[i]+c*slope[j])+slow/(4*samples))
        else:
            diff = (a*z[i]-c*z[j])/2
            total = (a*z[i]+c*z[j])/2
        for name, b in (("plain", PLAIN), ("best", BEST)):
            x = float(pair(i, j, b)[2])
            terms = bern(x+diff)+bern(x-diff)
            if not separated:
                terms -= bern(x+total)+bern(x-total)
            out[name] += float(terms.mean())/(a*c)
    out["bound"] = float(bound) if separated else None
    return out


def windows(powers=range(5, 42, 3), samples=65537):
    """Rows by r=log2(N), R=N^2. Bound excludes floating-point roundoff."""
    assert samples > 0
    return {r: _window(r, samples, r > 17) for r in powers}


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=int, default=65537)
    parser.add_argument("--powers", type=int, nargs="+", default=range(5, 42, 3))
    args = parser.parse_args()
    direct_check()
    hist = census()
    print("Exact angle and slot checks passed.")
    print("Branches, distinct values, minimum, minimizers, maximum, maximizers")
    print(sum(hist.values()), len(hist), min(hist), hist[min(hist)], max(hist), hist[max(hist)])
    print("Limits: independent 1, plain", limit(PLAIN), "chosen", limit(BEST))
    print("r n independent plain chosen analytical_integration_error")
    for r, row in windows(args.powers, args.samples).items():
        bound = row["bound"]
        print(r, row["n"], *(f"{row[k]:.10f}" for k in ("ind", "plain", "best")),
              f"{bound:.3g}" if bound is not None else "midpoints")
