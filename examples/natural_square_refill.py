"""Check natural starts 0 <= n < q^2 using independent sieve readouts (k=3).

The first computation uses prime neighbors of q^2. The second evaluates all
legal hole readouts on gcd-filtered windows and compares the actual start sets.
"""
from bisect import bisect_left
from math import gcd, isqrt, prod

from refresh_frequency import record


def primes_through(limit):
    prime = bytearray([1]) * (limit + 1)
    prime[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if prime[p]:
            prime[p * p::p] = bytes(len(prime[p * p::p]))
    return [p for p in range(2, limit + 1) if prime[p]]


def square_intervals(q, primes, k):
    w = q * q
    i = bisect_left(primes, w)
    before = [w] + list(reversed(primes[i - k - 1:i]))
    after = primes[i:i + k + 1]
    assert len(after) == k + 1 and before[-1] > q
    intervals = []
    for j in range(k + 1):
        lo = max(before[j + 1], after[k - j] - 2 * q) + 1
        hi = min(before[j], w - 1)
        if lo <= hi:
            intervals.append((lo, hi))
    return sorted(intervals)


def check_stage(q):
    primes = primes_through(2 * q * q)
    r = primes[primes.index(q) + 1]
    wheel = prod(p for p in primes if p < q)
    w = q * q
    units = [x for x in range(w + 2 * q) if gcd(x, wheel) == 1]
    intervals = square_intervals(q, primes, 3)
    head = [1] + [p for p in primes if q <= p < 3 * q]
    first = {n for n in range(q + 1)
             if bisect_left(head, n + 2 * q) - bisect_left(head, n) >= 5}
    predicted = first.copy()
    for lo, hi in intervals:
        predicted.update(range(lo, hi + 1))

    # Absolute coordinates translate the hole labels bijectively. The actual
    # q-hole here is zero. Cache identical windows seen at neighboring starts.
    actual = set()
    cache = {}
    for n in range(w):
        bounds = (bisect_left(units, n), bisect_left(units, n + 2 * q))
        if bounds not in cache:
            old = units[bounds[0]:bounds[1]]
            middle = [x for x in old if x % q]
            carry = {x for x in record(old, q) if x % q}
            cache[bounds] = record(middle, r) - carry
        assert len(cache[bounds]) <= 1
        if cache[bounds]:
            actual.add(n)
    assert actual == predicted
    return len(first), len(actual) - len(first), len(actual), intervals


if __name__ == "__main__":
    print("q  first  square  total  square intervals (inclusive)")
    for stage in (11, 13, 17, 23, 31, 47, 101):
        print(stage, *check_stage(stage))
