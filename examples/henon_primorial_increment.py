"""Two-phase mean and its successive increments on whole sieve wheels.

A single zero block accounts for the background. Subtracting it removes
log(6) from each raw step. The estimates include the analytic truncation
radius separately for each of the two wheels being compared.
"""

from collections import Counter
from functools import cache
from math import prod

from henon_primorial_certificate import D, PRIMES, display, logs


N = 22
K = N+2
SCALE = 10**12
RADIUS = -((-45*30**N*SCALE)//(44*59**N))


def counts(primes):
    m = prod(primes)
    bits = bytearray([1])*m
    for p in primes:
        bits[p//2::p] = bytes(m//p)
    h = prod(p-1 for p in primes)
    assert sum(bits) == h
    for j in range(K):
        bits.append(bits[j])
    state = 0
    mask = (1 << K)-1
    for v in bits[:K]:
        state = (state << 1) | v
    frequencies = Counter()
    for t in range(m):
        frequencies[state] += 1
        state = ((state << 1) & mask) | bits[t+K]
    assert sum(frequencies.values()) == m
    assert sum(w.bit_count()*v for w, v in frequencies.items()) == K*h
    return frequencies


@cache
def combined(w):
    a, b = logs(w, K, 1)
    c, d = logs(w, K, -1)
    return a+c, b+d


def mean_minus_empty(primes):
    m = prod(primes)
    frequencies = counts(primes)
    a, b = combined(0)
    lo, hi = -m*b, -m*a
    for w in sorted(frequencies):
        x, y = combined(w)
        lo += frequencies[w]*x
        hi += frequencies[w]*y
    den = 4*m*D
    # Each mean includes two raw steps and averages two phases. After
    # division, the truncation error is at most (45/44) q^N per mean.
    return lo*SCALE//den-2*RADIUS, -((-hi*SCALE)//den)+2*RADIUS


def main():
    previous = None
    for i, p in enumerate(PRIMES, 1):
        primes = PRIMES[:i]
        m, h = prod(primes), prod(q-1 for q in primes)
        lo, hi = mean_minus_empty(primes)
        assert lo <= hi < 0
        normalized = display((lo*m, hi*m), SCALE*h, 9)
        if previous is None:
            step = "n/a"
        else:
            a, b, old_m, old_h = previous
            assert lo > b
            step = display(((lo-b)*old_m*p, (hi-a)*old_m*p), SCALE*old_h, 9)
        previous = lo, hi, m, h
        print(p, "mean - empty", display((lo, hi), SCALE, 9),
              "normalized", normalized, "scaled step", step, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    main()
