"""Section 6.15. Count strict words by inverting the endpoint sign matrix.

All signs are proved using fixed-point enclosures. No trajectory sampling.
One symbol is read every two original steps. Python 3.10+, standard library.
"""

from collections import Counter
from functools import lru_cache
from math import log

BITS = 640
ONE = 1 << BITS
N = 256


def cubic(x):
    return ((x - 2 * ONE) * x + 2 * ONE**2) * x - 2 * ONE**3


def critical():
    lo, hi = ONE, 2 * ONE
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if cubic(mid) > 0:
            hi = mid
        else:
            lo = mid
    assert cubic(lo) < 0 < cubic(hi)
    return lo, hi


C = critical()


def log_ratio(a, b):
    """Enclose 2 atanh(a/b) with 0 <= a/b <= 1/3, in units of 2^-BITS."""
    assert 0 <= 3 * a <= b
    lo = hi = 0
    x, y = a * ONE // b, -(-a * ONE // b)
    aa, bb = a * a, b * b
    k = 1
    while y > 1:
        lo += 2 * x // k
        hi -= -2 * y // k
        x, y = x * aa // bb, -(-y * aa // bb)
        k += 2
    # Remaining tail <= 2 * y / (1 - 1/9) ticks.
    return lo, hi + 3


LOG2 = log_ratio(1, 3)


@lru_cache(maxsize=None)
def log_gap(t):
    """Enclose 1/log(t+2)^2 by integer arithmetic."""
    q = t + 2
    k = q.bit_length() - 1
    a, b = log_ratio(q - 2**k, q + 2**k)
    lo, hi = k * LOG2[0] + a, k * LOG2[1] + b
    return ONE**3 // hi**2, -(-ONE**3 // lo**2)


def parameters(t0, size, power):
    """Start at t0-1. Optional power schedules have the same initial gap."""
    out = []
    for j in range(2 * size + 1):
        if power:
            a, b = log_gap(t0 - 1)
            num, den = 16**power, (16 + j)**power
            d = a * num // den, -(-b * num // den)
        else:
            d = log_gap(t0 - 1 + j)
        out.append((C[0] - d[1], C[1] - d[0]))
    return out


def step(x, u):
    lo, hi = x
    assert lo > 0 or hi < 0, "Unresolved zero. Increase precision."
    if hi < 0:
        lo, hi = -hi, -lo
    return ONE + ((-u[1] * hi * hi) >> (2 * BITS)), ONE - ((u[0] * lo * lo) >> (2 * BITS))


def row(params, i, size, radius=None):
    """Products of successive endpoint signs at time i and first nonpositive time."""
    if radius is None:
        u = params[2 * i]
        x = ONE - u[1], ONE - u[0]
    else:
        x = -radius[1], -radius[0]
    product, first = 1, None
    signs = []
    for k in range(size - i):
        assert x[0] > 0 or x[1] < 0
        if x[1] < 0:
            product = -product
            if k and first is None:
                first = k
        signs.append(product)
        if k + 1 < size - i:
            j = 2 * (i + k)
            middle = step(x, params[j + 1])
            assert middle[0] > 0
            x = step(middle, params[j + 2])
    return signs, first


def counts(t0, size, power=0, radius=None):
    """First row of S^{-1} and its partial sums. Compare with the run bounds."""
    params = parameters(t0, size, power)
    hits = [1] + [0] * size
    numbers, depth = [1], []
    for i in range(size):
        signs, first = row(params, i, size, radius if i == 0 else None)
        depth.append(first)
        for j, sign in enumerate(signs, i + 1):
            hits[j] -= hits[i] * sign
        assert 0 <= hits[i + 1] <= numbers[i]
        numbers.append(numbers[i] + hits[i + 1])
    if radius is None:
        # Each forbidden block must fit: check the sharp finite truncations
        # of the theorem with integers. The final incomplete blocks are omitted.
        for length in range(1, size + 1):
            den_lo = den_hi = num_lo = num_hi = 1
            for i, m in enumerate(depth[:length]):
                if m is None:
                    # M_i >= size-i. Use this lower bound for the sufficient rule.
                    m = size - i
                if i + m < length:
                    den_hi <<= m + 1
                    num_hi *= 2**(m + 1) - 1
                if i + m <= length and m >= 2:
                    den_lo <<= m - 1
                    num_lo *= 2**(m - 1) - 1
            assert (num_lo << length) <= numbers[length] * den_lo
            assert numbers[length] * den_hi <= (num_hi << length)
    return numbers, depth


def check_previous_window():
    radius = 54 * ONE // 100, -(-54 * ONE // 100)
    for n, expected in [(4_000_000, 6754), (4_500_000, 6756), (4_672_434, 6760),
                        (4_800_000, 6762), (4_999_999, 6764)]:
        numbers, _ = counts(n - 12, 13, radius=radius)
        assert numbers[13] == expected
        print(f"n={n}, 25 consecutive symbols: {numbers[13]}")


def check_calendar():
    """Search even start times for the first full language, kappa=1."""
    for m in range(4, 9):
        length = m + 1

        def complete(index):
            params = parameters(1000 + 2 * index, length, 0)
            # The negative endpoint agrees with the positive one after step one.
            return row(params, 0, length)[1] is None

        lo, hi = 0, 1
        assert not complete(lo)
        while not complete(hi):
            lo, hi = hi, 2 * hi
        while lo + 1 < hi:
            mid = (lo + hi) // 2
            if complete(mid):
                hi = mid
            else:
                lo = mid
        start = 1000 + 2 * hi
        old = counts(start - 2, length)[0][-1]
        new = counts(start, length)[0][-1]
        assert old == 2**length - 2 and new == 2**length
        print(f"L={length}, T_{m}={start}, counts {old} -> {new}")


def main():
    check_previous_window()
    check_calendar()
    for power in (0, 1, 2):
        numbers, depth = counts(1000, N, power)
        print("log drift" if not power else f"power {power}", "resolved depths", Counter(depth))
        for n in (16, 32, 64, 128, N):
            p = numbers[n] / (1 << n)
            print(f"{n:3d}  {numbers[n]}  p={p:.10g}  -log(p)={-log(p):.10f}")


if __name__ == "__main__":
    main()
