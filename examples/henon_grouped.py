"""Reversible two-bit sieve returns, integer reference heights, g=0, nu=1.

Input words are written in chronological order, most significant bit first.
All counts, means and Walsh energies use integer or rational arithmetic.
"""
from fractions import Fraction
from math import isqrt

import numpy as np

from henon_align_origin import counts
from henon_fold import cutoff
from natural_square_refill import primes_through


GROUPED = (0, 1, 2)
PLAIN = (0, 0, 0)
MERGED = (0, 1, 1)
SHIFTED = (0, 1, 2, "row")
RULES = (GROUPED, PLAIN, MERGED, SHIFTED)


def offset(m, r):
    """Angle word for §12.154, constant on the relevant position blocks."""
    t = 2*(m//6)
    z = 0
    for j in range(1, t+1):
        if (r >> (t+2*j-2)) & 3 == 3:
            z ^= 1 << (m-(j & -j).bit_length())
    return z


def multiplicity(m, r, j):
    """Number of hits of the position-block label, at H3=1, H5=2."""
    start = (r >> (2*j)) << (2*j)
    left = 2*((1 << m)+start)-1
    return int(left % 3 == 1)+int(left % 5 == 2)


def rank(m, word, r, rule=GROUPED):
    """m angle bits from m+m%2 input bits. word may be an array."""
    bits = m+m%2
    a = 0*word
    for j in range(1, bits//2+1):
        uv = word >> (bits-2*j)
        u, v = (uv >> 1) & 1, uv & 1
        mode = rule[multiplicity(m, r, j)]
        x, y = ((u, v), (v, u ^ v), (u ^ v, u))[mode]
        a = 2*a+(x ^ ((r >> (2*j-2)) & 1))
        if 2*j <= m:
            a = 2*a+(y ^ ((r >> (2*j-1)) & 1))
    return a ^ offset(m, r) if rule == SHIFTED else a


def check(rule=GROUPED, depth=8):
    """Check every row and word, and compare paths across all blocks."""
    prefixes = {d: [] for d in range(1, depth+1)}
    for m in range(1, depth+1):
        M, K = 1 << m, 1 << (m+m%2)
        words = np.arange(K)
        table = np.array([rank(m, words, r, rule) for r in range(M)])
        assert np.all(np.sort(table, axis=1) == np.repeat(np.arange(M), K//M))
        for d in range(1, m+1):
            D, Q = 1 << d, 1 << (d+d%2)
            first = table >> (m-d)
            assert np.all(np.sort(first.T.reshape(-1, D)) == np.arange(D))
            # Input beyond the group boundary has no effect on this prefix.
            reduced = first[:, ::K//Q]
            assert np.array_equal(first, np.repeat(reduced, K//Q, axis=1))
            prefixes[d].append(reduced)

    maxima = []
    for d, blocks in prefixes.items():
        paths = np.vstack(blocks)
        D = 1 << d
        expected = np.repeat(np.arange(D), 1+d%2)
        assert np.all(np.sort(paths, axis=1) == expected)
        # For every source prefix there are exactly one or two possible
        # complete input prefixes through the end of its last group.
        largest = 1
        if d % 2:
            for row in paths:
                first, second = np.argsort(row).reshape(D, 2).T
                if np.any(paths[:, first] != paths[:, second]):
                    largest = 2
        maxima.append(largest)
    return maxima


def block(m, stop, rules):
    """Sweep all rank thresholds once and place each event in every rule."""
    M, K = 1 << m, 1 << (m+m%2)
    events = {rule: np.zeros((stop, K), dtype=np.int64) for rule in rules}
    totals = np.zeros(stop, dtype=np.int64)
    words = np.arange(K)
    for r in range(M):
        n = M+r
        # m_n lies strictly between 2n-1 and 2n. No event before X=2n.
        k = np.fromiter((cutoff(M, n, x) for x in range(2*n, stop)),
                        dtype=np.int64, count=stop-2*n)
        totals[2*n:] += (K//M)*k
        j = np.arange(k[-1])
        whole, pos = divmod(j, M)
        wanted = np.where(whole % 2, M-1-pos, pos)
        heights = 2*n+np.searchsorted(k, j, side="right")
        for rule in rules:
            ranks = rank(m, words, r, rule)
            inv = np.argsort(ranks).reshape(M, K//M)
            assert np.all(ranks[inv] == np.arange(M)[:, None])
            np.add.at(events[rule], (heights[:, None], inv[wanted]), 1)
    for a in events.values():
        np.cumsum(a, axis=0, out=a)
        assert np.array_equal(a.sum(axis=1), totals)
    return events


def all_counts(T=2048, rules=RULES):
    """Return {rule: count[X, word]} for 0 <= X < 2T, using one common word."""
    assert 4 <= T <= 2048 and T & (T-1) == 0
    depth = int(T).bit_length()-2
    N = 1 << (depth+depth%2)
    Y = {rule: np.zeros((2*T, N), dtype=np.int64) for rule in rules}
    for m in range(depth+1):
        for rule, a in block(m, 2*T, rules).items():
            Y[rule].reshape(2*T, a.shape[1], -1)[:] += a[:, :, None]
    return Y


def stats(Y, T):
    """Window means of total variance, U1, U2, xor and their summed energy."""
    T = int(T)
    N = Y.shape[1]
    assert N % 4 == 0 and 2*T <= len(Y)
    # Each row varies by at most one. Center first to bound int64 sums.
    a = Y[T:2*T]-Y[T:2*T, :1]
    assert np.max(abs(a)) < T and 4*T**3*N**2 < 2**63
    total = N*(a*a).sum(axis=1)-a.sum(axis=1)**2
    q = a.reshape(T, 4, -1).sum(axis=2)
    z, x, y, w = q.T
    energies = [(z+x-y-w)**2, (z-x+y-w)**2, (z-x-y+w)**2]
    joint = sum(energies)
    assert np.array_equal(joint, 4*(q*q).sum(axis=1)-q.sum(axis=1)**2)
    assert np.all(joint <= total)
    return tuple(Fraction(int(v.sum()), T*N*N) for v in (total, *energies, joint))


def natural_word(depth=12):
    """Same prime order as henon_full.natural, with one sieve per packet."""
    assert 1 <= depth <= 12
    last = word = 0
    packets = []
    for m in range(1, depth+1):
        M = 1 << m
        start = max(8*M+1, M**4, last)+1
        size = max(256, 48*m*M)
        flags = bytearray([1])*size
        for p in primes_through(isqrt(start+size-1)):
            first = max(p*p-start, (-start) % p)
            flags[first::p] = bytes(len(flags[first::p]))
        pp = [start+i for i, keep in enumerate(flags) if keep][:m*M]
        assert len(pp) == m*M
        last = pp[-1]
        parity = sum((p*q-1)//2 for p, q in zip(pp[::2], pp[1::2], strict=True)) % 2
        packets.append(str(parity))
        word = (word << 1) | ((word & 1) ^ parity)
    return "".join(packets), word


def natural(tables):
    """Compare the event sweep with direct integer spectral thresholds."""
    packets, seed = natural_word()
    print("packets", packets, "word", format(seed, "012b"))
    direct = {}
    for rule, Y in tables.items():
        N = Y.shape[1]
        direct[rule] = Y[:, seed*N//4096]
        check_sum = np.zeros(len(Y), dtype=np.int64)
        for m in range(len(Y).bit_length()-2):
            M = 1 << m
            word = seed >> (12-m-m%2)
            order = [rank(m, word, r, rule) for r in range(M)]
            assert sorted(order) == list(range(M))
            check_sum += counts(M, order, len(Y)-1)
        assert np.array_equal(check_sum, direct[rule])
    for rule in (PLAIN, MERGED, SHIFTED):
        diff = direct[GROUPED]-direct[rule]
        changed = np.flatnonzero(diff)
        print("grouped minus", rule, "changes", len(changed), "first", changed[:1],
              "range", diff.min(), diff.max())
    for x in (8, 10, 128, 256, 512, 1024, 2048, 4095):
        if x < len(direct[GROUPED]):
            print("natural X, grouped, plain, merged, shifted", x, *(direct[r][x] for r in RULES))


if __name__ == "__main__":
    for m in range(6, 25):
        r = 15 << (2*(m//6))
        assert r < (1 << m) and multiplicity(m, 0, 1) == multiplicity(m, r, 1)
        assert offset(m, r) == 3 << (m-2)
    for rule in RULES:
        print(rule, "maximum choices by prefix length", check(rule))
    tables = all_counts()
    print("rule, T, total variance, U1, U2, xor, joint, share")
    for rule, Y in tables.items():
        for j in range(6, 12):
            T = 1 << j
            values = stats(Y, T)
            print(rule, T, *(float(x) for x in values), float(values[-1]/values[0]))
            print("exact", *values)
    natural(tables)
