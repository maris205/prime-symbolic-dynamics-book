"""§11.27. Delayed physical directions in dyadic sieve permutations.

Python 3.10+ and NumPy. Exact path constraints, no sampled directions.
The origin counts use the two-channel reference spectrum with nu=1.
"""
from collections import Counter
from itertools import combinations
from math import comb

import numpy as np

from henon_anticorrelation import omega, primes_after, refine
from henon_deterministic import reference
from henon_sharing import children, families
from henon_shear import direct_count


RULES = ("ind", "local", "shift")


def matching(m, rule):
    """Map a target (level, position block, parent) to (source, flip)."""
    assert rule in RULES and m >= 2 and m & (m-1) == 0
    depth = m.bit_length()-1
    edges = {}
    if rule == "ind":
        return edges
    flip = int(rule == "shift")
    for ell in range(2, depth):
        d = 1 << (ell-1)
        for p in range(m//(2*d)):
            k = ((p+1) & -(p+1)).bit_length()
            if ell+k > depth:
                continue
            q = 1 << k
            assert p % q == q//2-1
            block = (p//q-flip) % (m//(2*d*q))
            for a in range(0, d, 2):
                target = (ell+k, block, (a+1)*q+1)
                assert target not in edges and target[2] < d*q
                edges[target] = ((ell, p, a), flip)
    donors = {src for src, flip in edges.values()}
    assert len(donors) == len(edges) and donors.isdisjoint(edges)
    return edges


def path_matrix(m, edges):
    """M² times the joint probabilities for all (row, final rank) pairs."""
    depth = m.bit_length()-1
    paths = []
    for i in range(m):
        for rank in range(m):
            mask = ones = 0
            for ell in range(1, depth+1):
                d = 1 << (ell-1)
                gate = (ell, i//(2*d), rank*d//m)
                (level, p, a), flip = edges.get(gate, (gate, 0))
                pos = (level-1)*(m//2)+p*(1 << (level-1))+a
                bit = ((i//d) ^ (rank*2*d//m) ^ flip) & 1
                mask |= 1 << pos
                ones |= bit << pos
            # Every terminal path imposes depth distinct fair conditions.
            assert mask.bit_count() == depth
            paths.append((mask, ones))
    result = np.array([
        [0 if (x ^ y) & u & v else 1 << (u & v).bit_count()
         for v, y in paths] for u, x in paths], dtype=np.int64)
    assert np.all(np.diag(result) == m)
    view = result.reshape(m, m, m, m)
    assert np.all(view.sum(axis=3) == m) and np.all(view.sum(axis=2) == m)
    return result


def response(m, gate, bits):
    """Half differences multiplied by parent width in grid points."""
    ell, p, a = gate
    d = 1 << (ell-1)
    i = np.arange(2*d*p, 2*d*(p+1))
    r = np.arange(m//d*a, m//d*(a+1))
    sign = (1-2*((i//d) % 2))[:, None]*(1-2*((r*2*d//m) % 2))
    idx = i[:, None]*m+r
    return i, idx, sign, (bits[:, idx]*sign).sum(axis=2)


def verify(m):
    """Check the whole covariance identity, then contract spectral tables."""
    baseline = path_matrix(m, {})
    heights = np.arange(1, 513)
    _, table = reference(m, np.arange(m, 2*m), heights)
    bits = table.reshape(len(heights), m*m).astype(np.int64)
    for rule in RULES[1:]:
        edges = matching(m, rule)
        diff = path_matrix(m, edges)-baseline
        mixed = np.zeros_like(diff)
        by_lag = np.zeros((m.bit_length(), len(bits)), dtype=np.int64)
        lengths = Counter()
        for dst, (src, flip) in edges.items():
            lag = dst[0]-src[0]
            lengths[lag] += 1
            d = 1 << (src[0]-1)
            i, x, sx, left = response(m, src, bits)
            j, y, sy, right = response(m, dst, bits)
            # Ordinary arrival weight for siblings a and a+1. Same half
            # excludes the pair; opposite halves in one d-block double it.
            same = i[:, None]//d == j//d
            excluded = i[:, None]//(d//2) == j//(d//2)
            lam = (1-2*flip)*np.where(excluded, 0, np.where(same, 2, 1))
            mixed[x[:, :, None, None], y] += (
                lam[:, None, :, None]*sx[:, :, None, None]*sy)
            by_lag[lag] += ((left @ lam)*right).sum(axis=1)
        assert np.array_equal(diff, mixed+mixed.T)
        total = by_lag.sum(axis=0)
        expected_edges = {16: [4, 1], 32: [12, 4, 1]}
        assert [lengths[k] for k in sorted(lengths)] == expected_edges[m]
        expected_changes = {16: (9088, 9600), 32: (124672, 133888)}
        assert np.count_nonzero(diff) == expected_changes[m][rule == "shift"]
        if m == 32:
            rows = {"local": {236: (22, 87, 0), 454: (-48, -49, 0)},
                    "shift": {236: (-69, -71, 0), 211: (220, 5, 0)}}
            for x, terms in rows[rule].items():
                assert tuple(by_lag[1:4, x-1]) == terms
                assert bits[x-1] @ diff @ bits[x-1] == 2*sum(terms)
            if rule == "shift":
                assert tuple(np.count_nonzero(np.sign(total) == s)
                             for s in (-1, 0, 1)) == (224, 80, 208)
        for h in (0, 56, 110, 230, 511, total.argmin(), total.argmax()):
            assert bits[h] @ diff @ bits[h] == 2*total[h]
        print(rule, "M", m, "edges by lag", sorted(lengths.items()),
              "changed entries", np.count_nonzero(diff), "of", diff.size)
        for lag in sorted(lengths)+[0]:
            values = by_lag[lag] if lag else total
            hist = tuple(int(np.count_nonzero(np.sign(values) == k)) for k in (-1, 0, 1))
            print("lag", lag or "all", "signs (-,0,+)", hist, "sum", values.sum(),
                  "minimum (X,value)", values.argmin()+1, values.min(),
                  "maximum", values.argmax()+1, values.max())
        print("X, M^2 times mixed covariance by lag")
        for h in sorted({total.argmin(), total.argmax(), 63, 127, 210, 235, 255, 453, 511}):
            print(h+1, *(by_lag[k, h] for k in sorted(lengths)), "total", total[h])


def origin_blocks(max_m=256):
    """Generate all fixed ranks. Reserve each original prime pair in place."""
    blocks = {1: {rule: np.array([0]) for rule in RULES}}
    last = 0
    for depth in range(1, max_m.bit_length()):
        m = 1 << depth
        eta = np.array([sum(comb(omega(4*n+e), 2) for e in (-1, 1))
                        for n in range(m, 2*m)])
        primes = primes_after(max(8*m+1, m**4, last), depth*m)
        last = primes[-1]
        bits = np.array([((p*r-1)//2) % 2
                         for p, r in zip(primes[::2], primes[1::2], strict=True)])
        blocks[m] = {}
        for rule in RULES:
            cells = np.zeros(m, dtype=np.int64)
            edges = matching(m, rule)
            physical = {}
            for ell, layer in enumerate(bits.reshape(depth, m//2), 1):
                d = 1 << (ell-1)
                pairs = families(cells, 2*d)
                swaps = np.empty_like(layer)
                for t, (left, right) in enumerate(pairs):
                    key = (ell, t//d, t % d)
                    if key in edges:
                        source, flip = edges[key]
                        swaps[t] = physical[source] ^ flip
                    else:
                        swaps[t] = layer[t] ^ (eta[left] < eta[right])
                    physical[key] = swaps[t]
                nxt = children(cells, pairs, 2*d, swaps)
                if rule == "ind":
                    assert np.array_equal(nxt, refine(cells, 2*d, layer, eta))
                cells = nxt
            blocks[m][rule] = cells
    return blocks


def origin_counts(blocks):
    """Reference tables versus direct integer endpoints for all 512 heights."""
    x = np.arange(1, 513, dtype=np.int64)
    counts = {rule: np.zeros_like(x) for rule in RULES}
    for m, ranks in blocks.items():
        assert 16*m*m*(len(x)*8*m)**2 < 2**63
        for heights in np.split(x, 16):
            k, bits = reference(m, np.arange(m, 2*m), heights)
            whole = (k//m).sum(axis=1)
            for rule, order in ranks.items():
                values = whole + bits[:, np.arange(m), order].sum(axis=1)
                assert np.array_equal(values, [direct_count(m, order, int(t)) for t in heights])
                counts[rule][heights-1] += values
    sample = {16, 32, 64, 128, 188, 256, 384, 512}
    for r, s in combinations(RULES, 2):
        diff = x[counts[r] != counts[s]]
        assert (len(diff), diff[0]) == {
            ("ind", "local"): (362, 45), ("ind", "shift"): (371, 19),
            ("local", "shift"): (375, 19)
        }[r, s]
        print(r, "vs", s, "different heights", len(diff), "first six", diff[:6].tolist())
        t = int(diff[0])
        sample.add(t)
        changed = []
        for m, ranks in blocks.items():
            k, bits = reference(m, np.arange(m, 2*m), np.array([t]))
            for row, (a, b) in enumerate(zip(ranks[r], ranks[s], strict=True)):
                if bits[0, row, a] != bits[0, row, b]:
                    changed.append((m+row, a, b, k[0, row]))
                    print("X", t, "n", m+row, "ranks", a, b, "k", k[0, row])
        assert changed == ([(21, 14, 12, 13)] if t == 45 else [(9, 7, 6, 7)])
    print("X", *RULES)
    for t in sorted(sample):
        print(t, *(counts[rule][t-1] for rule in RULES))
    return counts


if __name__ == "__main__":
    for m in (16, 32):
        verify(m)
    origin_counts(origin_blocks())
