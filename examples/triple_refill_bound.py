"""A lower bound for the number of q# units in [x,x+6r), for every q# unit x.

Here q,r are consecutive primes and q >= 5. A value >= 5 excludes three
refills of a first-three record: its first five points cannot span 6r.
The bound sums the losses available to each prime separately.
"""
from math import gcd


def prime_numbers(limit):
    primes = []
    for candidate in range(2, limit + 1):
        if all(candidate % p for p in primes if p * p <= candidate):
            primes.append(candidate)
    return primes


def local_bound(x_phase, base, r, further_primes):
    # The even displacements 2j are the only possible units from an odd x.
    indices = [j for j in range(3 * r) if gcd(x_phase + 2 * j, base) == 1]
    bound = len(indices)
    for p in further_primes:
        sizes = [0] * p
        for j in indices:
            sizes[j % p] += 1
        # x is a unit, so the congruence x + 2j = 0 mod p cannot have j = 0 mod p.
        bound -= max(sizes[1:])
    return bound


def wheel_bound(q, r, base, primes):
    further = [p for p in primes if p <= q and base % p]
    return min(local_bound(x, base, r, further)
               for x in range(base) if gcd(x, base) == 1)


def main():
    primes = prime_numbers(139)
    print("q  r  base  lower_bound_per_window")
    for i in range(primes.index(5), len(primes) - 1):
        q, r = primes[i:i + 2]
        print(f"{q:3} {r:3} {30:4} {wheel_bound(q, r, 30, primes):3}")
    # At 137 the separate loss estimate with base 30 drops below five.
    # Resolve the residues modulo 7 jointly with 2, 3 and 5 on this stage.
    print(f"137 139  210 {wheel_bound(137, 139, 210, primes):3}")


if __name__ == "__main__":
    main()
