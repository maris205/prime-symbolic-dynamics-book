"""§11.25. Reversible finite permutations on position-angle tiles.

Python 3.10+ and NumPy. The H grid uses a=51/50 and nearest-integer
rounding (ties toward positive infinity). No zero data enter the rules.
The finite origin counts use the same unperturbed speeds as §11.24.
"""
from collections import Counter
from itertools import product
from math import comb, gcd

import numpy as np

from henon_anticorrelation import omega, primes_after, refine
from henon_deterministic import reference
from henon_sharing import children, families
from henon_shear import direct_count


RULES = ("ind", "A4", "H4", "A8", "H8")


def center(t, q):
    return (t+q//2) % q - q//2


def kick(q, i, num=51, den=50):
    """Round K - (num/den)i²/K with a single exact floor."""
    k = q//4
    return k + (den*k - 2*num*i*i)//(2*den*k)


def step(q, kind, z, num=51, den=50):
    """One step on centered representatives in [-q/2,q/2)."""
    i, j = z
    if kind == "H":
        return center(kick(q, i, num, den)-j, q), i
    if kind == "A":
        return center(i+j, q), center(i+2*j, q)
    raise ValueError(kind)


def inverse(q, kind, z, num=51, den=50):
    u, v = z
    if kind == "H":
        return v, center(kick(q, v, num, den)-u, q)
    if kind == "A":
        return center(2*u-v, q), center(v-u, q)
    raise ValueError(kind)


def cycles(q, kind, num=51, den=50):
    """Return centered cycles in iterate order, each from its least cell."""
    assert q >= 4 and q & (q-1) == 0 and den > 0
    seen, orbits = set(), []
    for start in product(range(-q//2, q//2), repeat=2):
        if start in seen:
            continue
        orbit, z = [], start
        while z not in seen:
            seen.add(z)
            orbit.append(z)
            w = step(q, kind, z, num, den)
            assert inverse(q, kind, w, num, den) == z
            if kind == "H":
                assert step(q, kind, w[::-1], num, den) == z[::-1]
            z = w
        assert z == start == min(orbit)
        orbits.append(orbit)
    assert len(seen) == q*q
    return orbits


def statistics(orbits):
    """Number, maximum period, maximum visits to any position in a cycle."""
    visits = max(max(Counter(i for i, _ in orbit).values()) for orbit in orbits)
    return len(orbits), max(map(len, orbits)), visits


def grid_check():
    print("q | A: cycles, longest, visits | H: cycles, longest, visits | changed columns")
    for h in range(2, 9):
        q = 2**h
        a, henon = cycles(q, "A"), cycles(q, "H")
        assert len(a) == 2*q-2 and max(map(len, a)) == 3*q//4
        for orbit in a:
            i, j = orbit[0]
            # The additive order in the tile is q / gcd(i,j,q).
            order = q//gcd(i, j, q)
            assert len(orbit) == (1 if order == 1 else 3*max(1, order//4))
        changed = sum((kick(q, i)-kick(q, i, 1, 1)) % q != 0
                      for i in range(-q//2, q//2))
        print(q, statistics(a), statistics(henon), changed)
        if q in (4, 8):
            for name, orbits in (("A", a), ("H", henon)):
                hist = Counter(map(len, orbits))
                print(f"{name}{q}: period -> count", dict(sorted(hist.items())))


def layout(m, ell, rule):
    """Flatten family indices b*d+a. Use only the leader's prime pair."""
    d = 2**(ell-1)
    n = m//(2*d)
    slots = np.arange(n*d).reshape(n, d)
    flip = np.zeros_like(slots)
    if rule != "ind":
        q = int(rule[1:])
        if min(n, d) >= q:
            assert n % q == d % q == 0
            for orbit in cycles(q, rule[0]):
                u, v = orbit[0]
                # Broadcast the leader number over all aligned tiles.
                leaders = slots[u+q//2::q, v+q//2::q].copy()
                for r, (i, j) in enumerate(orbit):
                    slots[i+q//2::q, j+q//2::q] = leaders
                    # Restart at the leader, even on an odd cycle.
                    flip[i+q//2::q, j+q//2::q] = r % 2
    src = slots.ravel()
    assert np.array_equal(src[src], src) and not flip.ravel()[src].any()
    return src, flip.ravel()


def origin_blocks(max_m=256):
    """Keep all slot numbers fixed across rules. Rank only at leaders."""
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
                src, flip = layout(m, ell, rule)
                left, right = pairs[src].T
                swaps = bits[src] ^ (eta[left] < eta[right]) ^ flip
                nxt = children(cells, pairs, D, swaps)
                if rule == "ind":
                    assert np.array_equal(nxt, refine(cells, D, bits, eta))
                cells = nxt
            blocks[m][rule] = cells
            if rule != "ind" and m < 2*int(rule[1:])**2:
                assert np.array_equal(cells, blocks[m]["ind"])
    return blocks


def first_difference(blocks, q, t):
    """Identify all differing rows at the first unequal total."""
    rows = []
    for m, ranks in blocks.items():
        k, bits = reference(m, np.arange(m, 2*m), np.array([t]))
        a, h = ranks[f"A{q}"], ranks[f"H{q}"]
        for r, (u, v) in enumerate(zip(a, h, strict=True)):
            if bits[0, r, u] != bits[0, r, v]:
                assert k[0, r] < m  # Here the active ranks are 0..k-1.
                rows.append((m+r, int(u), int(v), int(k[0, r])))
    assert rows == {4: [(34, 8, 14, 14)], 8: [(135, 55, 50, 52)]}[q]
    print(f"X={t}: (n, A rank, H rank, exclusive cutoff)", rows)


def origin_counts(blocks):
    """Two integer counts per block per rule at every height 1..512."""
    assert max(blocks) == 256
    x = np.arange(1, 513, dtype=np.int64)
    counts = {rule: np.zeros_like(x) for rule in RULES}
    for m, ranks in blocks.items():
        # Bound the largest intermediate in reference() and cap array size.
        assert 16*m*m*(len(x)*8*m)**2 < 2**63
        for heights in np.split(x, 16):
            k, bits = reference(m, np.arange(m, 2*m), heights)
            whole = (k//m).sum(axis=1)
            for rule, order in ranks.items():
                values = whole + bits[:, np.arange(m), order].sum(axis=1)
                direct = [direct_count(m, order, int(t)) for t in heights]
                assert np.array_equal(values, direct)
                counts[rule][heights-1] += values
    print("origin ranks, first 16")
    for m in (32, 64, 128):
        for rule in RULES:
            print(m, rule, blocks[m][rule][:16].tolist())
    sample = {16, 32, 64, 128, 188, 225, 234, 256, 320, 384, 448, 512}
    for q in (4, 8):
        diff = x[counts[f"A{q}"] != counts[f"H{q}"]]
        print(f"A{q} vs H{q}: {sum(diff <= 256)} different heights up to 256,",
              f"{len(diff)} up to 512, first 6", diff[:6].tolist())
        first_difference(blocks, q, int(diff[0]))
        sample.add(int(diff[0]))
    print("origin reference counts, X", *RULES)
    for t in sorted(sample):
        print(t, *(counts[rule][t-1] for rule in RULES))
    return counts


if __name__ == "__main__":
    grid_check()
    origin_counts(origin_blocks())
