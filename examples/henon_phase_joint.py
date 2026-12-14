"""Exact joint signs, old words and complete local mask histories.

Run with Python 3.10+ and NumPy. The largest wheel (111,546,435 cells)
is visited in 23 blocks. No random sampling or phase resets. Counters,
Walsh sums and checks are integers; only the printed ratios use floats.
"""

from fractions import Fraction
from math import prod

import numpy as np


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23)
ORDERS = range(1, 6)
STARTS = range(6)  # through 17; H_* <= 8
WIDTH = 8


def size(j):
    return prod(PRIMES[:j+1])


def survivors(j):
    return prod(q-1 for q in PRIMES[:j+1])


def critical(i):
    return round(Fraction(size(i), survivors(i))**2)


def read_block(j, offset, n, initial):
    """Sieve independently, with a right halo for every forward word.

    Each sign is encoded by its exponent in (-1)^e; entry precedes the
    current cell. Parity is unchanged by uint8 wraparound during cumsum.
    """
    sieve = np.ones(n+WIDTH-1, dtype=np.uint8)
    for p in PRIMES[:j+1]:
        sieve[(p//2-offset) % p::p] = 0
    s = int(sieve[:n].sum(dtype=np.int64))
    entry = np.empty(n, dtype=np.uint8)
    entry[0] = initial
    np.cumsum(sieve[:n-1], dtype=np.uint8, out=entry[1:])
    entry[1:] &= 1
    entry[1:] ^= initial
    final = initial ^ (s % 2)
    assert (int(entry[-1]) ^ int(sieve[n-1])) == final
    word = sieve[:n].copy()
    for h in range(1, WIDTH):
        word <<= 1
        word |= sieve[h:h+n]
    return entry, word, final, s


def histogram(old, new, signs, i, j):
    """Index by change category, old critical word and absolute entry signs.

    Change categories: 0 = unchanged, 1 = changed after first cell only,
    2 = changed in the first cell (possibly also later). This also gives
    exact counts for the shorter one-cell test.
    """
    h, d = critical(i), j-i+1
    assert 1 < h <= WIDTH and d <= 6
    assert not (new & ~old).any()
    diff = old ^ new
    changed = (diff >> (WIDTH-1)) + (diff >= (1 << (WIDTH-h)))
    key = changed.astype(np.int32)
    key <<= h
    key |= old >> (WIDTH-h)
    key <<= d
    key |= signs >> i
    bins = np.bincount(key, minlength=3 << (h+d))
    return bins.reshape(3, 1 << h, 1 << d)


def prepare_history(words, i, j):
    """In radix k+2, one digit counts layers survived at each of H sites.

    The masks are nested, so digit 0 means already absent at layer 0,
    digits 1..k record the deletion layer and k+1 means still present.
    The oldest words repeat in every block of the last wheel.
    """
    h, base = critical(i), j-i+2
    alphabet = np.arange(1 << WIDTH, dtype=np.int32)
    code = np.zeros_like(alphabet)
    for r in range(h):
        code *= base
        code += (alphabet >> (WIDTH-1-r)) & 1
    prefix = code[words[i]]
    for t in range(i+1, j):
        prefix += code[words[t]]
    return code, prefix


def history_histogram(prepared, new, signs, i, j):
    code, prefix = prepared
    key = code[new]
    key += prefix
    key <<= j-i+1
    key |= signs >> i
    rows = (j-i+2)**critical(i)
    return np.bincount(key, minlength=rows << (j-i+1)).reshape(rows, -1)


def check_history(i, j, bins, table):
    """Project all history counts back to the separate old-word table."""
    h, base = critical(i), j-i+2
    labels = np.flatnonzero(table.sum(axis=1))
    counts = table[labels]
    old = np.zeros_like(labels)
    new = np.zeros_like(labels)
    for r in range(h):
        digit = (labels // base**r) % base
        old += (digit > 0).astype(np.int64) << r
        new += (digit == base-1).astype(np.int64) << r
    change = (old ^ new) >> (h-1)
    change += (old != new)
    projection = np.zeros_like(bins)
    np.add.at(projection, (change, old), counts)
    np.testing.assert_array_equal(projection, bins)
    first = np.zeros((base, table.shape[1]), dtype=np.int64)
    np.add.at(first, labels // base**(h-1), counts)
    return first, counts


def walsh(n):
    """Columns index subsets; bit 0 always denotes the earliest layer."""
    return np.array([[(-1)**((a & b).bit_count()) for b in range(n)]
                     for a in range(n)], dtype=np.int64)


def tv(counts):
    """TV from the same row marginal times uniform independent columns."""
    n = counts.shape[1]
    error = np.abs(n*counts-counts.sum(axis=1, keepdims=True)).sum()
    return Fraction(int(error), 2*n*int(counts.sum()))


def check(i, j, h, bins, paths):
    """Verify unchanged counts for each old word and entrance, then Walsh sums."""
    k, n = j-i, size(j)
    primes = PRIMES[i+1:j+1]
    assert h <= primes[0] and bins.sum() == n
    counts = bins.sum(axis=0)
    # Absolute signs (e_0,...,e_k) and (e_0,R_1,...,R_k) differ by
    # a permutation of columns. R_j = e_{j-1} e_j.
    labels = np.arange(2 << k)
    relative = labels ^ ((labels << 1) & ((2 << k)-1))
    assert len(np.unique(relative)) == len(labels)
    permuted = np.empty_like(counts)
    permuted[:, relative] = counts
    ratios = permuted.reshape(len(counts), 1 << k, 2).transpose(0, 2, 1)
    old_counts = ratios.sum(axis=2)
    assert not (old_counts % prod(primes)).any()
    # For an old word with m surviving cells, each new prime p has
    # exactly p-m good residues. The CRT makes these choices independent.
    copies = np.array([prod(p-w.bit_count() for p in primes)
                       for w in range(1 << h)], dtype=np.int64)
    unchanged = bins[0].reshape(1 << h, 1 << k, 2).sum(axis=1)
    np.testing.assert_array_equal(unchanged, old_counts//prod(primes)*copies[:, None])
    changed = n-int(bins[0].sum())
    per_step = [Fraction(h*survivors(t-1), size(t)) for t in range(i+1, j+1)]
    assert max(per_step) <= Fraction(changed, n) <= sum(per_step)
    if k == 1:
        assert changed == h*survivors(i)

    coefficients = counts @ walsh(2 << k)
    np.testing.assert_array_equal(coefficients[:, 0], counts.sum(axis=1))
    np.testing.assert_array_equal((coefficients**2).sum(axis=1),
                                  (2 << k)*(counts**2).sum(axis=1))
    # Walsh products of R alone are exactly the even subsets of the E's.
    even = [a for a in range(2, 2 << k) if a.bit_count() % 2 == 0]
    ratio_coeff = ratios.sum(axis=1) @ walsh(1 << k)
    index = np.array([a ^ (a << 1) for a in range(1, 1 << k)])
    assert sorted(index) == even
    np.testing.assert_array_equal(ratio_coeff[:, 1:], coefficients[:, index])
    # Supremum over all |F(W)| <= 1 for each nonempty character.
    weighted = np.abs(coefficients[:, 1:]).sum(axis=0)
    plain = np.abs(coefficients[:, 1:].sum(axis=0))
    peak = int(plain.max())
    peak_ratio = int(np.abs(ratio_coeff[:, 1:].sum(axis=0)).max())
    worst = int(weighted.max())
    assert peak_ratio <= peak <= worst
    joint_tv = tv(counts)
    ratio_tv = tv(ratios.reshape(-1, 1 << k))
    assert joint_tv == tv(permuted)
    assert Fraction(worst, 2*n) <= joint_tv <= Fraction(int(weighted.sum()), 2*n)
    assert Fraction(peak_ratio, 2*n) <= ratio_tv
    hist_tv = tv(paths)
    path_permuted = np.empty_like(paths)
    path_permuted[:, relative] = paths
    path_ratios = path_permuted.reshape(-1, 1 << k, 2).transpose(0, 2, 1)
    hist_rtv = tv(path_ratios.reshape(-1, 1 << k))
    hist_coeff = paths @ walsh(2 << k)
    np.testing.assert_array_equal(hist_coeff.sum(axis=0), coefficients.sum(axis=0))
    hist_weighted = np.abs(hist_coeff[:, 1:]).sum(axis=0)
    assert np.all(hist_weighted >= weighted)
    assert joint_tv <= hist_tv == tv(path_permuted) and ratio_tv <= hist_rtv
    assert Fraction(int(hist_weighted.max()), 2*n) <= hist_tv
    assert hist_tv <= Fraction(int(hist_weighted.sum()), 2*n)
    print(f"{PRIMES[i]:2} {PRIMES[j]:2} {k} {h} {n:9}  "
          f"{peak/n:.8f} {peak_ratio/n:.8f} {worst/n:.8f}  "
          f"{float(joint_tv):.8f} {float(ratio_tv):.8f}  "
          f"{changed/n:.8f} {float(sum(per_step)):.8f}  "
          f"{hist_weighted.max()/n:.8f} {float(hist_tv):.8f} {float(hist_rtv):.8f}")
    return peak, peak_ratio, joint_tv, ratio_tv, changed, hist_tv, hist_rtv


def main():
    assert len(PRIMES) <= 8
    words = {}
    history = previous = None
    print(" z  v k H         M   max|E|    max|R|    max|E*F|   "
          "TV(E|W)    TV(R|W,E0)   changed    step-sum   "
          "max|E*Fhist| TV(E|hist) TV(R|hist,E0)")
    for j, p in enumerate(PRIMES):
        last = j == len(PRIMES)-1
        starts = [i for i in STARTS if j-i in ORDERS]
        tables = {i: 0 for i in starts}
        paths = {i: 0 for i in starts}
        block = size(j-1) if last else size(j)
        if j and not last:
            history = np.tile(history, p)
            words = {i: np.tile(word, p) for i, word in words.items()}
        prepared = {i: prepare_history(words, i, j) for i in starts}
        initial = total = 0
        for offset in range(0, size(j), block):
            entry, word, initial, s = read_block(j, offset, block, initial)
            total += s
            if j:
                # Independent quotient identity from the preceding wheel.
                u = (np.arange(block, dtype=np.int32) + offset + p//2)//p
                u[u == len(previous)] = 0
                np.testing.assert_array_equal(entry ^ (history >> (j-1)), previous[u])
                signs = history | (entry << j)
            else:
                signs = entry
            for i in starts:
                tables[i] += histogram(words[i], word, signs, i, j)
                paths[i] += history_histogram(prepared[i], word, signs, i, j)
        assert initial == 0 and total == survivors(j)
        for i, bins in tables.items():
            h = critical(i)
            short = bins.reshape(3, 2, 1 << (h-1), -1).sum(axis=2)
            short[0] += short[1]
            short[1] = 0
            first, full = check_history(i, j, bins, paths[i])
            a = check(i, j, 1, short, first)
            b = check(i, j, h, bins, full)
            assert a[:2] == b[:2] and all(x <= y for x, y in zip(a[2:], b[2:]))
        if not last:
            history, previous = signs, entry
            words = {i: w for i, w in words.items() if j+1-i in ORDERS}
            words[j] = word


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    main()
