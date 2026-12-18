"""§11.24. Sheared sharing on a finite grid and at the natural sieve origin.

Run with Python 3.10+ and NumPy. The checks cover exact integer layouts and
reference counts, not limiting variances. Number prime pairs before sharing.
"""
from math import comb, isqrt

import numpy as np

from henon_anticorrelation import omega, primes_after
from henon_deterministic import reference
from henon_sharing import children, families

RULES = ("zero+", "unit-", "alt4", "quadratic-", "mix15")


def policy(m, ell, rule):
    """Group size and shear at one layer. 'flat4' is a collision control."""
    j = m.bit_length()-1
    assert m == 2**j and 1 <= ell <= j
    if rule == "mix15":
        rule = "zero+" if j % 15 < 4 else "alt4"
    assert rule in (*RULES[:-1], "flat4")
    g = 4 if rule in ("alt4", "flat4") else 2
    n = m // 2**ell
    if n < g or (ell == 1 and rule != "zero+"):
        return 1, np.zeros(n, dtype=np.int64), False
    if rule == "quadratic-":
        v = np.arange(n//g, dtype=np.int64)
        k = (2*v+1)**2 - (2*v)**2
        assert np.array_equal(k, 4*v+1)
    else:
        slope = {"zero+": 0, "unit-": 1, "alt4": (-1)**ell, "flat4": 1}[rule]
        k = np.full(n//g, slope, dtype=np.int64)
    return g, k, rule != "zero+"


def layout(m, ell, rule):
    """For each physical (block, parent), return first-block slot and flip."""
    d = 2**(ell-1)
    g, k, alternate = policy(m, ell, rule)
    b = np.arange(m//(2*d), dtype=np.int64)
    base = (b//g)*g
    shift = ((b % g)*k[b//g])[:, None]
    physical = np.arange(d)
    a = (physical-shift) % d
    slots = base[:, None]*d+a
    flip = (b % 2 if alternate else np.zeros_like(b))[:, None]
    # Check the inverse layout against the forward translation on each row.
    assert np.all(np.sort(a, axis=1) == physical)
    assert np.all((a+shift) % d == physical)
    fresh, repeats = np.unique(slots, return_counts=True)
    assert np.array_equal(fresh, np.arange(m//2).reshape(-1, g, d)[:, 0, :].ravel())
    assert np.all(repeats == g)
    return slots, flip


def predecessors(m, ell, rule, depth):
    """One row per common source. Columns list all possible earlier slots."""
    g, k, _ = policy(m, ell, rule)
    assert g == 4 and depth in (1, 2)
    d, width = 2**(ell-1), 2**depth
    b = np.arange(4*len(k)).reshape(-1, 4)
    # Each source a feeds the four parents (a+i*k) mod d, i=0,1,2,3.
    q = (np.arange(d)[None, :, None] + k[:, None, None]*np.arange(4)) % d
    now, _ = layout(m, ell, rule)
    assert np.all(now[b[:, None, :], q] == b[:, :1, None]*d+np.arange(d)[None, :, None])
    earlier, _ = layout(m, ell-depth, rule)
    blocks = width*b[:, None, :, None] + np.arange(width)
    return earlier[blocks, q[:, :, :, None]//width].reshape(-1, 4*width)


def collision_experiment():
    """Check the last two layers crossing the present d-row halves."""
    total = collisions = 0
    for j in range(7, 11):
        m = 2**j
        checked = 0
        for ell in range(5, j-1):
            for depth in (1, 2):
                slots = predecessors(m, ell, "alt4", depth)
                assert np.all(np.diff(np.sort(slots, axis=1), axis=1) > 0)
            flat = predecessors(m, ell, "flat4", 1)
            repeat = (np.diff(np.sort(flat, axis=1), axis=1) == 0).any(axis=1)
            assert np.array_equal(repeat, np.arange(len(flat)) % 2 == 1)
            checked += len(flat)
            collisions += int(repeat.sum())
        print(f"M={m}, d=16..{m//8}: {checked} disjoint source sets at both depths")
        total += checked
    print(f"alt4: 0/{total} collisions; flat4, depth 1: {collisions}/{total}")
    for rule in ("alt4", "flat4"):
        print(f"{rule} M=128 d=16 a=1, depth 1: {predecessors(128, 5, rule, 1)[1].tolist()}")


def origin_blocks(max_m=128):
    """Rank by eta only in source families, then copy physical directions."""
    blocks = {1: {rule: np.array([0]) for rule in RULES}}
    last = 0
    for j in range(1, max_m.bit_length()):
        m = 2**j
        primes = primes_after(max(8*m+1, m**4, last), j*m)
        last = primes[-1]
        raw = np.array([((p*r-1)//2) % 2
                        for p, r in zip(primes[::2], primes[1::2], strict=True)])
        eta = np.array([sum(comb(omega(4*n+e), 2) for e in (-1, 1))
                        for n in range(m, 2*m)])
        blocks[m] = {}
        for rule in RULES:
            cells = np.zeros(m, dtype=np.int64)
            for ell, bits in enumerate(raw.reshape(j, m//2), 1):
                D = 2**ell
                pairs = families(cells, D)
                slots, flip = layout(m, ell, rule)
                left, right = pairs[slots].transpose(2, 0, 1)
                swaps = bits[slots] ^ (eta[left] < eta[right]) ^ flip
                cells = children(cells, pairs, D, swaps.ravel())
            blocks[m][rule] = cells
        expected = "zero+" if j % 15 < 4 else "alt4"
        assert np.array_equal(blocks[m]["mix15"], blocks[m][expected])
    assert blocks[8]["zero+"].tolist() == [3, 7, 0, 5, 2, 6, 1, 4]
    return blocks


def direct_count(m, ranks, x):
    """Count integer l directly using the two endpoints of the frequency band."""
    total = 0
    for n, v in enumerate(ranks, m):
        p, q = 2*(2*n-1)*(2*n), 4*n-1
        rad = (4*m)**2*((x*q)**2-p*p)
        if rad >= 0:
            limit = isqrt(rad)//p
            offset = 2*int(v)+1
            total += (limit-offset)//(4*m) + (limit+offset)//(4*m) + 1
    return total


def quadrature_check():
    """Compare the unfactored moments in (7) with the products in §12.104 (6)."""
    from henon_shear_certificate import J
    nodes, weights = np.polynomial.legendre.leggauss(64)
    t = (nodes+1)/2

    def integrate(f, breaks):
        # x = u + (v-u)t² handles the singular power at the first endpoint.
        return sum(np.sum(weights*t*(v-u)*f(u+(v-u)*t**2))
                   for u, v in zip(breaks, breaks[1:]))

    def kernel(y):
        return ((1-abs(y))**3-4*np.maximum(.5-abs(y), 0)**3)/6

    for p in (3, 1):
        gamma = (4-p)/2
        worst = 0
        for r in range(1, 7):
            def second(x):
                z = x+2*r-2
                return (1-abs(x-1))*(z**gamma+(z+2)**gamma-2*(z+1)**gamma)

            moment = integrate(second, [0, 1, 2])
            for j in range(1, 9):
                integral = integrate(lambda y: kernel(y)*(j+y)**(-p/2),
                                     [-1, -.5, 0, .5, 1])
                direct = (-1/8 if p == 3 else 1/3)*integral*moment
                product = (2**.5/8 if p == 3 else 2*2**.5)*float(J(p, r).mid())*float(J(p, j).mid())
                worst = max(worst, abs(direct-product))
        print(f"p={p}: 48 integral checks; max absolute deviation {worst:.4g}")
        assert worst < 1e-13


def experiment():
    quadrature_check()
    collision_experiment()
    blocks = origin_blocks()
    x = np.arange(1, 257, dtype=np.int64)
    counts = {rule: np.zeros_like(x) for rule in RULES}
    for m, ranks in blocks.items():
        k, bits = reference(m, np.arange(m, 2*m), x)
        whole = (k//m).sum(axis=1)
        for rule, order in ranks.items():
            values = whole + bits[:, np.arange(m), order].sum(axis=1)
            assert np.array_equal(values, [direct_count(m, order, int(t)) for t in x])
            counts[rule] += values
    differing = x[counts["unit-"] != counts["quadratic-"]]
    for rule in RULES:
        print(f"{rule:>10} M=8 {blocks[8][rule].tolist()} M=16 {blocks[16][rule].tolist()}")
    print("unit- vs quadratic-: differing X", differing.tolist())
    print("full reference counts, K=0, nu=1")
    print("X", *RULES)
    for t in sorted({16, 32, 64, 128, 256, *differing[:3]}):
        print(t, *(counts[rule][t-1] for rule in RULES))


if __name__ == "__main__":
    experiment()
