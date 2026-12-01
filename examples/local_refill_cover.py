"""Local covering certificate for the centered 29# configurations (Chapter 7).

Run with Python 3.8+. No wheel starts or precomputed templates are inputs.
Hole h at prime p means that the center m satisfies m = -h (mod p).
"""
from collections import defaultdict
from math import gcd, prod


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29)
R = 31
INTERIOR = frozenset(range(-R + 2, R, 2))


def local_covers():
    """Enumerate endpoint-safe hole assignments leaving at most two interiors."""
    choices = {
        p: [(h, frozenset(d for d in INTERIOR if d % p == h))
            for h in range(p) if h not in {-R % p, R % p}]
        for p in PRIMES
    }

    def extend(holes, live):
        remaining = PRIMES[len(holes):]
        if not remaining:
            if len(live) <= 2:
                yield holes
            return
        # Summing individual maxima allows overlaps, hence only overestimates
        # how many of the still-live offsets could disappear.
        budget = sum(max(len(live & cut) for _, cut in choices[p])
                     for p in remaining)
        if len(live) - budget > 2:
            return
        p = remaining[0]
        for h, cut in choices[p]:
            yield from extend(holes + (h,), live - cut)

    yield from extend((), INTERIOR)


def surviving_offsets(offsets, holes):
    return [d for d in sorted(offsets) if
            all(d % p != h for p, h in zip(PRIMES, holes))]


def center(holes):
    """Recover the even center m in [0, 29#) by CRT."""
    m, modulus = 0, 2
    for p, h in zip(PRIMES, holes):
        lift = ((-h - m) * pow(modulus, -1, p)) % p
        m += modulus * lift
        modulus *= p
    return m


def main():
    solutions = list(local_covers())
    by_prefix = defaultdict(list)
    for holes in solutions:
        by_prefix[holes[:-1]].append(holes[-1])
    print("primes:", PRIMES)
    print("extendable prefixes (including empty):",
          [len({h[:i] for h in solutions}) for i in range(len(PRIMES) + 1)])
    print("through 23, up to reflection: holes | live interior | final holes")
    for prefix, last in sorted(by_prefix.items()):
        reflected = tuple(-h % p for p, h in zip(PRIMES, prefix))
        if prefix <= reflected:
            print(prefix, surviving_offsets(INTERIOR, prefix), sorted(last), sep=" | ")

    wheel = 2 * prod(PRIMES)
    print("interior center m | live interior after 29 | old offset removed by 29")
    for m, holes in sorted((center(h), h) for h in solutions):
        if m == 0:
            continue
        old = surviving_offsets(INTERIOR, holes[:-1])
        new = surviving_offsets(INTERIOR, holes)
        # The first four old positions start with -31. Distinct residues make
        # their union the complete one-hole first-three record for 29.
        assert len(old) == 3 and len({d % 29 for d in [-R] + old}) == 4
        assert len(new) == 2 and len({d % R for d in [0] + new}) == 3
        assert gcd(m, wheel) == 66
        neighborhood = [d for d in range(-35, 36) if gcd(m + d, wheel) == 1]
        assert neighborhood == [-35, -R, *new, R, 35]
        carry = set([-R] + new)
        middle = neighborhood[1:]  # all four eligible starts are after -35
        second_record = set()
        for b in range(R):
            kept = [d for d in middle if d % R != b]
            assert len(kept) >= 3
            second_record.update(kept[:3])
        assert second_record - carry == {R, 35}
        print(m, new, sorted(set(old) - set(new)), sep=" | ")


if __name__ == "__main__":
    main()
