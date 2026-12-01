"""Reproduce moving-half-wheel counts with integer arithmetic (Python 3.10+).

For p=11,13 the check sums each translated half-wheel from its actual starts.
For all p, gcd tests of the two boundary terms suffice to compute increments.
Trial division provides a separate comparison on the prime-detecting window.
"""
from collections import Counter
from math import gcd, isqrt


def odd_wheel(p):
    """Product of all odd primes below p, which is half the full wheel."""
    half = 1
    for q in range(3, p, 2):
        if gcd(half, q) == 1:
            half *= q
    return half


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def boundary_increment(n, half):
    lag2 = gcd(n * (n + 2), half) == 1
    lag6 = gcd(n * (n + 6), half) == 1
    return (1 if n % 2 == 0 else -1) * (lag6 - 2 * lag2)


def direct_contrast(a, half):
    """Add both double-endpoint indicators over the entire shifted window."""
    modulus = 2 * half
    value = 0
    for n in range(a, a + half):
        if gcd(n, modulus) == 1:
            value += (gcd(n + 6, modulus) == 1) - 2 * (gcd(n + 2, modulus) == 1)
    return value


def verify_direct_sums(p, half):
    stop = p * p - 6
    previous = direct_contrast(0, half)
    if previous != 2:
        raise AssertionError(f"Half-wheel origin failed at p={p}")
    for n in range(stop):
        current = direct_contrast(n + 1, half)
        if current - previous != boundary_increment(n, half):
            raise AssertionError(f"Direct window and boundary disagree at p={p}, n={n}")
        previous = current


def decoded_counts(p, stop, half):
    counts = Counter(boundary_increment(n, half) for n in range(p, stop, 2))
    n2 = counts[1] + counts[2]
    n6 = counts[-1] + counts[1]
    both = counts[1]

    # Compare with all possible starts, using primality only.
    primes = {k for k in range(p, stop + 6) if is_prime(k)}
    starts = range(p, stop)
    expected = (
        sum(n in primes and n + 2 in primes for n in starts),
        sum(n in primes and n + 6 in primes for n in starts),
        sum(n in primes and n + 2 in primes and n + 6 in primes for n in starts),
    )
    if (n2, n6, both) != expected:
        raise AssertionError(f"Decoded and prime counts disagree at p={p}, stop={stop}")
    return counts, n2, n6, both


def check_dyadic_correction(p, half):
    # There is exactly one power of two in [p,2p); for these odd p it is 2b.
    b = 1 << (p.bit_length() - 1)
    expected = int(p == b + 3) + int(p == b + 1) * (int(is_prime(p + 2)) - 2)
    hits = {}
    for n in range(p + 1, 2 * p, 2):
        delta = boundary_increment(n, half)
        if delta:
            hits[n] = delta
    if hits != ({2 * b: expected} if expected else {}):
        raise AssertionError(f"Even boundary terms disagree at p={p}: {hits}")
    return expected


def main():
    cutoffs = (11, 13, 17, 19, 31, 59, 127, 257)
    print("Direct sums for p=11,13 at every start from 0 through p^2-6.")
    print("All rows below use boundary increments and independent trial division.")
    print("p  interval       freq(-1,0,1,2)      N2   N6   both   even correction")
    for p in cutoffs:
        half = odd_wheel(p)
        if p in (11, 13):
            verify_direct_sums(p, half)
        correction = check_dyadic_correction(p, half)
        for stop, name in ((2 * p, "[p,2p)"), (p * p - 6, "[p,p^2-6)")):
            counts, n2, n6, both = decoded_counts(p, stop, half)
            histogram = tuple(counts[k] for k in (-1, 0, 1, 2))
            if stop == 2 * p:
                total_delta = sum(boundary_increment(n, half) for n in range(p, stop))
                if total_delta != 2 * n2 - n6 + correction:
                    raise AssertionError(f"Dyadic total disagrees at p={p}")
            print(f"{p:3}  {name:10}  {str(histogram):19} "
                  f"{n2:4} {n6:4} {both:5}   {correction if stop == 2 * p else '-'}")


if __name__ == "__main__":
    main()
