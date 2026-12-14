"""Certified per-step log L+ minus log L- on successive odd primorials.

Use the u=1 pair drive and rule II with the positive lift starting at A.
All numerical bounds use outward integer rounding. Timings are diagnostic.
Python 3.10+, standard library and sibling examples.
"""

from functools import cache, lru_cache
from math import isqrt, prod
from time import perf_counter

from henon_sieve_local_certificate import D, central_logs, log_ratio, stretch
from henon_twin_multiplier import display


PRIMES = (3, 5, 7, 11, 13, 17, 19)


def signed_blocks(primes, k):
    """One byte per odd site. The high bit of a k-bit word is its first bit."""
    m = prod(primes)
    bits = bytearray([1])*m
    for p in primes:
        bits[p//2::p] = bytes(m//p)
    assert sum(bits) == prod(p-1 for p in primes)
    for j in range(k):
        bits.append(bits[j])
    word = 0
    for bit in bits[:k]:
        word = (word << 1) | bit
    first, mask, e = word, (1 << k)-1, 1
    counts = {}
    for j in range(m):
        counts[word] = counts.get(word, 0)+e
        if bits[j]:
            e = -e
        word = ((word << 1) & mask) | bits[j+k]
    assert word == first and e == 1
    return {w: c for w, c in counts.items() if c}


def advance(left, center, right):
    """One Jacobi step on (10*c, D*y interval, D*r interval)."""
    a, y, _ = center
    lo = isqrt((D-left[1][1]-right[1][1])*10*D//a)
    hi = isqrt((D-left[1][0]-right[1][0])*10*D//a)+1
    assert lo > 0
    x = (lo, hi) if y[0] > 0 else (-hi, -lo)
    low, high = stretch(*left)
    return a, x, (5*D*D//high, -((-5*D*D)//low))


@lru_cache(maxsize=16384)
def pair(word, k, phase):
    """Two central raw states after k-2 rounds. Reuse overlapping subwords."""
    first = word >> (k-1)
    second = (word >> (k-2)) & 1
    next_phase = -phase if first else phase
    if k == 2:
        # Bit 0 sets the entering phase and the pair parameter of group 1.
        x, y = (next_phase, -next_phase) if second else (-1, -1)
        return ((60-first*second, (x*D//2,)*2, (0, 0)),
                (60, (y*D//2,)*2, (0, 0)))
    # The three length k-2 windows start at groups 0, 1, 2. Their central
    # groups give six adjacent raw sites at the same iteration depth.
    mask = (1 << (k-2))-1
    a, b = pair(word >> 2, k-2, phase)
    c, d = pair((word >> 1) & mask, k-2, next_phase)
    e, f = pair(word & mask, k-2, -next_phase if second else next_phase)
    u, v = advance(a, b, c), advance(b, c, d)
    w, z = advance(c, d, e), advance(d, e, f)
    return advance(u, v, w), advance(v, w, z)


def logs(word, k, phase):
    lower = upper = 0
    for state in pair(word, k, phase):
        lo, hi = stretch(*state)
        if hi < 0:
            lo, hi = -hi, -lo
        lower += log_ratio(lo)[0]
        upper += log_ratio(hi)[1]
    return lower, upper


@cache
def gap(word, k):
    a, b = logs(word, k, 1)
    c, d = logs(word, k, -1)
    return a-d, b-c


def certify(primes):
    start = perf_counter()
    m = prod(primes)
    for n in (22, 24, 26):
        k = n+2
        counts = signed_blocks(primes, k)
        # Check the accelerated recurrence against the full dependency cone.
        words = sorted(counts)
        for word in (words[0], words[len(words)//2], words[-1]):
            block = tuple((word >> i) & 1 for i in reversed(range(k)))
            for phase in (1, -1):
                assert logs(word, k, phase) == central_logs(block, phase)
        lower = upper = 0
        for word in words:
            lo, hi = gap(word, k)
            count = counts[word]
            lower += min(count*lo, count*hi)
            upper += max(count*lo, count*hi)
        den = 2*m*D
        tail = -((-den*45*30**n)//(22*59**n))
        assert lower <= upper
        if lower > tail or upper < -tail:
            print(f"M={m} n={n} nonzero blocks={len(counts)} "
                  f"seconds={perf_counter()-start:.2f}")
            print("  local", display((lower, upper), den, 18))
            print("  true ", display((lower-tail, upper+tail), den, 18))
            return "+" if lower > tail else "-"
        gap.cache_clear()
    raise ArithmeticError(f"Unresolved at M={m}, depth {n}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    signs = [certify(PRIMES[:i]) for i in range(1, len(PRIMES)+1)]
    print("Signs in wheel order:", " ".join(signs))
