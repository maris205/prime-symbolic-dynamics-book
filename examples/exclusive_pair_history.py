"""Track the first lost endpoint of terminal prime pairs on [p, p^2-6).

Run with Python 3.10 or later. The label (h,q) means only the pair
(n,n+h) survived after the triple (n,n+2,n+6) first split at q.
"""
from argparse import ArgumentParser
from collections import Counter
from math import gcd, isqrt

from pair_cancellation import primes_below


def least_factor(n):
    """Return the least divisor >= 2 of n >= 2 by trial division."""
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            return d
    return n


def from_factors(p):
    stop = p * p - 6
    factors = {n: least_factor(n) for n in range(p, stop + 6, 2)}
    triples = set()
    exclusive = {}
    for n in range(p, stop, 2):
        if factors[n] != n:
            continue
        hit2 = factors[n + 2] == n + 2
        hit6 = factors[n + 6] == n + 6
        if hit2 and hit6:
            triples.add(n)
        elif hit2:
            exclusive[n] = (2, factors[n + 6])
        elif hit6:
            exclusive[n] = (6, factors[n + 2])
    return triples, exclusive


def from_sieve_history(p):
    # After sieving by 2 every odd start has three live endpoints.
    triples = list(range(p, p * p - 6, 2))
    exclusive = {}
    births = Counter()
    for q in primes_below(p):
        if q == 2:
            continue
        # A later filter can only retain or extinguish an exclusive pair.
        exclusive = {n: (h, cause) for n, (h, cause) in exclusive.items()
                     if n % q and (n + h) % q}
        keep_triples = []
        for n in triples:
            if n % q == 0:
                continue
            hit2 = (n + 2) % q == 0
            hit6 = (n + 6) % q == 0
            if hit2:
                # An odd q cannot divide both n+2 and n+6.
                h = 6
            elif hit6:
                h = 2
            else:
                keep_triples.append(n)
                continue
            exclusive[n] = (h, q)
            births[h, q] += 1
        triples = keep_triples
    return set(triples), exclusive, births


def repeat_counts(pair_starts, h, earlier, band):
    """Condition on the extra point surviving earlier, then count all band hits."""
    counts = Counter()
    for n in pair_starts:
        extra = n + 8 - h
        if all(extra % q for q in earlier):
            hits = sum(extra % q == 0 for q in band)
            counts[hits] += 1
    return counts


def check_wheel_repeats():
    wheel = 2 * 3 * 5 * 7 * 11
    expected = Counter({0: 64, 1: 56, 2: 14, 3: 1})
    for h in (2, 6):
        starts = (n for n in range(wheel) if gcd(n * (n + h), wheel) == 1)
        if repeat_counts(starts, h, (2, 3), (5, 7, 11)) != expected:
            raise AssertionError(f"Wheel repeat histogram disagrees for lag {h}")
    print("Wheel 2310, conditional hits at 5,7,11 (0/1/2/3): 64/56/14/1")


def check_square_repeats(p, triples, exclusive):
    earlier = [q for q in primes_below(p) if q * q < p]
    band = [q for q in primes_below(p) if q * q >= p]
    for h in (2, 6):
        starts = triples | {n for n, (gap, _) in exclusive.items() if gap == h}
        counts = repeat_counts(starts, h, earlier, band)
        if any(k >= 4 for k in counts):
            raise AssertionError(f"Four large prime factors at p={p}, h={h}")
        print(f"Square p={p}, h={h}, conditional hits in [sqrt(p),p) "
              f"(0/1/2/3): {'/'.join(str(counts[k]) for k in range(4))}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--threshold", type=int, default=11,
                        help="first prime size counted in the late group (default 11)")
    parser.add_argument("--by-prime", action="store_true",
                        help="also print numbers born and retained for each prime layer")
    args = parser.parse_args()
    z = args.threshold
    if z < 5:
        parser.error("--threshold must be at least 5")

    check_wheel_repeats()
    print(f"p    h    q=3   5<=q<{z}   q>={z}   exclusive   triples")
    for p in (31, 127, 251, 509):
        triples, exclusive, births = from_sieve_history(p)
        reference_triples, reference_exclusive = from_factors(p)
        if (triples, exclusive) != (reference_triples, reference_exclusive):
            raise AssertionError(f"Disagreement of terminal starts or first divisors at p={p}")
        terminal = Counter(exclusive.values())
        for h in (2, 6):
            early = sum(count for (gap, q), count in terminal.items() if gap == h and 5 <= q < z)
            late = sum(count for (gap, q), count in terminal.items() if gap == h and q >= z)
            total = terminal[h, 3] + early + late
            print(f"{p:3}  {h:3}  {terminal[h, 3]:5}  {early:7}  {late:7}  {total:9}  {len(triples):7}")
        if args.by_prime:
            print("p  q  born2  terminal2  born6  terminal6")
            for q in primes_below(p):
                if q >= 3:
                    print(p, q, births[2, q], terminal[2, q], births[6, q], terminal[6, q])
        if p == 509:
            check_square_repeats(p, triples, exclusive)


if __name__ == "__main__":
    main()

