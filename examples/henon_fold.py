"""Nonlocal two-step Henon returns. Python 3.10+ and NumPy.

Each address is (level, position block, parent angle), levels from one.
The finite checks use the two-channel reference speeds s_j=j and nu=1.
All threshold arithmetic is done with Python integers.
"""
from collections import Counter
from math import comb, isqrt

import numpy as np

from henon_anticorrelation import omega, primes_after
from henon_sharing import children, families
from henon_shear import direct_count
from henon_tiles import inverse, step


def map_xy(i, y, r, alphas=(51, 53)):
    """Zero-based tile labels; alpha numerators are in units of 1/50."""
    assert r >= 4 and r & (r-1) == 0 and 0 <= i < r and 0 <= y < r
    z = i-r//2, y-r//2
    for num in alphas:
        z = step(r, "H", z, num, 50)
    return z[0]+r//2, z[1]+r//2


def tile_check():
    for r in (4, 8, 16, 32, 64):
        images = set()
        for i in range(r):
            for y in range(r):
                j, z = map_xy(i, y, r)
                images.add((j, z))
                point = j-r//2, z-r//2
                for num in (53, 51):
                    point = inverse(r, "H", point, num, 50)
                assert point == (i-r//2, y-r//2)
        assert len(images) == r*r


def matching(M):
    """Map each target address to the unique earlier source, with sign -1."""
    assert M >= 2 and M & (M-1) == 0
    m = M.bit_length()-1
    edges = {}
    for ell in range(2, m):
        d = 1 << (ell-1)
        Q = d//2
        for p in range(M//(2*d)):
            k = ((p+1) & -(p+1)).bit_length()
            if ell+k > m:
                continue
            q = 1 << k
            N = M//(2*q*d)
            r = min(1 << ((Q.bit_length()-1)//2), N)
            if r < 4:
                continue
            I = p//q
            assert p == q*I+q//2-1
            i = I % r
            for u in range(Q):
                y, low = divmod(u, Q//r)
                j, z = map_xy(i, y, r)
                P = I-i+j
                b = 2*(z*(Q//r)+low)+1
                dst = (ell+k, P, q*b+1)
                assert 0 <= P < N and 0 <= dst[2] < q*d
                assert dst not in edges and b != 2*u
                edges[dst] = (ell, p, 2*u)
    sources = set(edges.values())
    assert len(sources) == len(edges) and sources.isdisjoint(edges)
    return edges


def path_check(M, edges):
    """Visit every (row, rank) path. Each fixes exactly m distinct inputs."""
    m = M.bit_length()-1
    counts = Counter()
    for row in range(M):
        used = set()

        def visit(ell, d, a):
            if d == M:
                assert len(used) == m
                counts[len(used)] += 1
                return
            gate = (ell, row//(2*d), a)
            seed = edges.get(gate, gate)
            # Either next digit prescribes one of two opposite signs at seed.
            assert seed not in used
            used.add(seed)
            visit(ell+1, 2*d, 2*a)
            visit(ell+1, 2*d, 2*a+1)
            used.remove(seed)

        visit(1, 1, 0)
    assert counts == {m: M*M}
    print("M", M, "verified paths", counts[m], "inputs per path", m,
          "pairs by delay", sorted(Counter(t[0]-s[0] for t, s in edges.items()).items()))


def route(M, edges, negative=(), origin=None):
    """Physical signs specified by hand, or derived from a fixed origin.

    The origin option supplies every reserved bit in original index order.
    At the second visit use the opposite physical sign without re-sorting.
    """
    cells = np.zeros(M, dtype=np.int64)
    rows, flips = {}, {}
    for ell in range(1, M.bit_length()):
        d = 1 << (ell-1)
        pairs = families(cells, 2*d)
        swaps = np.empty(M//2, dtype=np.int64)
        for t, (left, right) in enumerate(pairs):
            gate = ell, t//d, t % d
            rows[gate] = int(left), int(right)
            if gate in edges:
                flip = flips[edges[gate]] ^ 1
            elif origin is not None:
                bits, eta = origin
                flip = bits[(ell-1)*(M//2)+t] ^ int(eta[left] < eta[right])
            else:
                flip = int(gate in negative)
            swaps[t] = flips[gate] = flip
        cells = children(cells, pairs, 2*d, swaps)
        assert np.all(np.sort(cells.reshape(-1, 2*d), axis=1) == np.arange(2*d))
    return rows, [int(v) for v in cells]


def cutoff(M, n, X):
    """The number of extra ranks, including all completed passes."""
    n, X = int(n), int(X)
    a, b = 2*(2*n-1)*(2*n), 4*n-1
    rad = (4*M)**2*max(0, (X*b)**2-a*a)
    return (isqrt(rad)//a+1)//2


def read_rank(M, k, v):
    whole, extra = divmod(k, M)
    return whole+int((M-1-v if whole % 2 else v) < extra)


def numerators(M, gates, row_cut, ell):
    """One pair of signed half-difference numerators per gate."""
    d = 1 << (ell-1)
    width = M//d

    def value(row, a):
        k = row_cut[row]
        u = k % (2*M)
        x = min(u, 2*M-u)-width*a
        return (1-2*(k//M % 2))*max(0, min(x, width-x))

    return {g: tuple(value(row, g[2]) for row in gates[g])
            for g in gates if g[0] == ell}


def sup_distance(M, g, h):
    assert g[0] == h[0]
    d = 1 << (g[0]-1)
    N = M//(2*d)
    u, v = abs(g[1]-h[1]), abs(g[2]-h[2])
    return max(min(u, N-u), min(v, d-v))


def witness(M, X, src, dst, expected, distances):
    """Hold other physical inputs at +1. Compare the four independent signs."""
    edges = matching(M)
    path_check(M, edges)
    assert edges[dst] == src
    gates, before = route(M, edges)
    _, after = route(M, edges, {src})
    cuts = [cutoff(M, n, X) for n in range(M, 2*M)]
    print("M", M, "X", X, "source", src, "target", dst)
    changed = set()
    for gate, distance in zip((src, dst), distances, strict=True):
        width = M//(1 << (gate[0]-1))
        table = numerators(M, gates, cuts, gate[0])
        a, b = table[gate]
        assert (a-b)*8 == -3*width and not (a and b)
        nearest = min(sup_distance(M, gate, g)
                      for g, h in table.items() if g != gate and any(h))
        assert nearest == distance
        print("gate", gate, "numerators", (a, b), "denominator", width,
              "nearest other response", nearest)
        left, right = gates[gate]
        assert (after[left], after[right]) == (before[right], before[left])
        delta = 0
        for row in gates[gate]:
            changed.add(row)
            k = cuts[row]
            y, z = (read_rank(M, k, v) for v in (before[row], after[row]))
            delta += z-y
            print("n, k, old rank, new rank, old count, new count",
                  M+row, k, before[row], after[row], y, z)
        assert delta == (1 if gate == src else -1)
    assert {i for i in range(M) if before[i] != after[i]} == changed
    detached = dict(edges)
    del detached[dst]
    totals = []
    for neg in (set(), {dst}, {src}, {src, dst}):
        _, ranks = route(M, detached, neg)
        if neg == {dst}:
            assert ranks == before
        elif neg == {src}:
            assert ranks == after
        n = sum(read_rank(M, k, v) for k, v in zip(cuts, ranks, strict=True))
        assert n == direct_count(M, ranks, X)
        totals.append(n)
    assert totals == [expected-1, expected, expected, expected+1]
    print("block counts for ++,+-,-+,--", *totals)


def origin_check(max_m=1024, max_x=2300):
    """Compare all integer heights 1..2300. The next block starts above 4095."""
    assert max_m & (max_m-1) == 0 and max_x < 4*max_m-1
    totals = [np.zeros(max_x+1, dtype=np.int64) for _ in (0, 1)]
    blocks = {}
    last = 0
    for depth in range(max_m.bit_length()):
        M = 1 << depth
        if M == 1:
            plains = folds = [0]
        else:
            primes = primes_after(max(8*M+1, M**4, last), depth*M)
            last = primes[-1]
            bits = [(p*r % 4)//2 for p, r in zip(primes[::2], primes[1::2], strict=True)]
            eta = [sum(comb(omega(4*n+e), 2) for e in (-1, 1)) for n in range(M, 2*M)]
            _, plains = route(M, {}, origin=(bits, eta))
            _, folds = route(M, matching(M), origin=(bits, eta))
        blocks[M] = plains, folds
        changed = sum(i != j for i, j in zip(plains, folds, strict=True))
        if M <= 1024:
            assert changed == {512: 89, 1024: 357}.get(M, 0)
        if changed:
            print("origin", M, "changed ranks", changed)
        for X in range(2*M-1, max_x+1):
            cuts = [cutoff(M, n, X) for n in range(M, 2*M)]
            for c, ranks in zip(totals, (plains, folds), strict=True):
                value = sum(read_rank(M, k, v) for k, v in zip(cuts, ranks, strict=True))
                assert value == direct_count(M, ranks, X)
                c[X] += value
    diff = np.flatnonzero(totals[0] != totals[1])
    print("origin changed heights", len(diff), "first", diff[:6].tolist())
    delta = totals[1]-totals[0]
    print("folded minus independent", sorted(Counter(delta[1:].tolist()).items()))
    if (max_m, max_x) == (1024, 2300):
        assert len(diff) == 327 and diff[:6].tolist() == [1155, 1161, 1168, 1169, 1182, 1197]
    if len(diff):
        X = int(diff[0])
        for M, (plains, folds) in blocks.items():
            for n, (u, v) in enumerate(zip(plains, folds, strict=True), M):
                k = cutoff(M, n, X)
                if read_rank(M, k, u) != read_rank(M, k, v):
                    print("first change X, n, k, ranks", X, n, k, u, v)
    sample = {512, 1024, 1100, 1400, 1500, 2000, 2048, 2300,
              *diff[:2], *diff[-1:], np.argmin(delta), np.argmax(delta)}
    for X in sorted(sample):
        if 1 <= X <= max_x:
            print("origin X, independent, folded", X, totals[0][X], totals[1][X])


if __name__ == "__main__":
    tile_check()
    witness(512, 14048, (6, 6, 28), (7, 1, 27), 9696, (2, 8))
    witness(1024, 21340, (6, 5, 8), (8, 3, 101), 14650, (3, 20))
    origin_check()
