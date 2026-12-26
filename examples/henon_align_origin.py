"""§11.29. Read the entire fixed sieve at H_p=(p-1)/2, including new signs."""
from collections import Counter
from math import comb, isqrt
import numpy as np
from henon_anticorrelation import omega, primes_after
from henon_align import links, SIEVE
from henon_sharing import families, children
from henon_shear import direct_count
from henon_fold import cutoff, read_rank, route

COLLAPSED = (SIEVE[0], SIEVE[1], SIEVE[1])


def ranks(M, bits, eta, edges):
    cells = np.zeros(M, dtype=np.int64)
    flips = {}
    for ell in range(1, M.bit_length()):
        d = 1 << (ell-1)
        pairs = families(cells, 2*d)
        swaps = np.empty(M//2, dtype=np.int64)
        for r, (left, right) in enumerate(pairs):
            g = ell, r//d, r % d
            if g in edges:
                src, eps = edges[g]
                value = flips[src] ^ int(eps < 0)
            else:
                value = bits[(ell-1)*(M//2)+r] ^ int(eta[left] < eta[right])
            swaps[r] = flips[g] = value
        cells = children(cells, pairs, 2*d, swaps)
    return list(map(int, cells))


def counts(M, order, bound):
    """Bin each level at the first integer height at or above it."""
    events = [0]*(bound+1)
    for n, v in enumerate(order, M):
        p, q = 2*(2*n-1)*(2*n), 4*n-1
        D = 4*M
        for start in (2*v+1, D-2*v-1):
            r = start
            while True:
                # ceil(sqrt(A) / B) = floor(sqrt(A-1)/B) + 1 for integers A,B>0.
                X = isqrt(p*p*(D*D+r*r)-1)//(q*D)+1
                if X > bound:
                    break
                events[X] += 1
                r += D
    out = np.cumsum(events)
    for X in (*range(1, bound+1, 137), bound):
        assert out[X] == direct_count(M, order, X)
    return out


def experiment():
    bound = 2300
    names = ("independent", "main", "collapsed", "two")
    sums = {name:counts(1, [0], bound) for name in names}
    last = 0
    first_rows = []
    for depth in range(1, 11):
        M = 2**depth
        pp = primes_after(max(8*M+1, M**4, last), depth*M)
        last = pp[-1]
        bits = [((p*r-1)//2) % 2 for p, r in zip(pp[::2], pp[1::2], strict=True)]
        eta = [sum(comb(omega(4*n+e), 2) for e in (-1, 1)) for n in range(M, 2*M)]
        tables = ({}, links(M), links(M, rule=COLLAPSED), links(M, two=True))
        block = {}
        for name, edges in zip(names, tables, strict=True):
            order = ranks(M, bits, eta, edges)
            block[name] = order
            if name == "independent":
                assert order == route(M, {}, origin=(bits, eta))[1]
            sums[name] += counts(M, order, bound)
        if M == 64:
            assert tables[1][5, 0, 2] == ((4, 2, 0), -1)
            assert tables[2][5, 0, 2] == ((4, 0, 0), 1)
        for n, (a, b) in enumerate(zip(block["main"], block["collapsed"], strict=True), M):
            k = cutoff(M, n, 156)
            if read_rank(M, k, a) != read_rank(M, k, b):
                first_rows.append((n, a, b, k))
    assert first_rows == [(78, 8, 10, 10)]
    print("first difference after collapsing double hits (row, ranks, cutoff)", first_rows)
    sample = {512, 1024, 1500, 2048, 2300}
    for name in ("independent", "collapsed", "two"):
        delta = sums["main"]-sums[name]
        change = np.flatnonzero(delta)
        assert (len(change), change[0]) == {
            "independent": (1853, 44), "collapsed": (1009, 156), "two": (1781, 44)
        }[name]
        print("main minus", name, len(change), "first", change[0],
              "histogram", sorted(Counter(delta[1:].tolist()).items()))
        sample.update((int(change[0]), int(delta.argmin()), int(delta.argmax())))
    print("X", *names)
    for X in sorted(sample):
        print(X, *(sums[name][X] for name in names))


if __name__ == "__main__":
    experiment()
