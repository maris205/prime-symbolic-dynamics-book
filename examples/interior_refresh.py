"""Find every four-root residue collision on selected primorial wheels (Python 3.10+).

Every position in the computation is an absolute, possibly lifted, integer.
For a fixed start this just relabels the queried holes by a common translation.
By default read until the old and intermediate records have both stabilized.
Use --width H to truncate to [start,start+H), or --details to inspect individual
four-root runs and their counts. The printed bins count integer starts, not runs.
"""
from argparse import ArgumentParser
from functools import lru_cache
from itertools import islice
from math import gcd, prod

from refresh_frequency import K, record


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def thin_window_roots(factors, r):
    """All units x with at most three units in [x,x+2r), one x per CRT phase."""
    primes = factors[1:]  # x is odd, so only x+2i, 0 <= i < r, can survive.
    cuts = [
        [sum(1 << i for i in range(h, r, p)) for h in range(1, p)]
        for p in primes
    ]

    @lru_cache(maxsize=None)
    def feasible(depth, mask):
        count = mask.bit_count()
        if count <= K:
            return True
        if depth == len(primes):
            return False
        # Upper bound on how many more positions all remaining primes can kill.
        capacity = sum(max((mask & cut).bit_count() for cut in choices)
                       for choices in cuts[depth:])
        if count - capacity > K:
            return False
        next_masks = {mask & ~cut for cut in cuts[depth]}
        return any(feasible(depth + 1, m) for m in next_masks)

    def visit(depth, mask, x, modulus):
        if depth == len(primes):
            yield x
            return
        p = primes[depth]
        inverse = pow(modulus, -1, p)
        # x+2h = 0 mod p.  The omitted h=0 would make x a nonunit.
        for h, cut in enumerate(cuts[depth], 1):
            after = mask & ~cut
            if feasible(depth + 1, after):
                lift = (-2 * h - x) * inverse % p
                yield from visit(depth + 1, after, x + modulus * lift, modulus * p)

    return sorted(visit(0, (1 << r) - 1, 1, 2))


def units_from(start, period):
    while True:
        if gcd(start, period) == 1:
            yield start
        start += 1


def full_record(start, period, prime):
    """Stop once every hole has three survivors. Further roots cannot enter."""
    roots = []
    class_counts = [0] * prime
    for x in units_from(start, period):
        roots.append(x)
        class_counts[x % prime] += 1
        if len(roots) - max(class_counts) >= K:
            return record(roots, prime)


def audit(q, width=None, details=False):
    index = PRIMES.index(q)
    factors = PRIMES[:index + 1]
    r = PRIMES[index + 1]
    period = prod(factors)
    old_period = period // q
    candidates = thin_window_roots(factors, r)
    counts = {"boundary": [0, 0], "interior": [0, 0]}  # bins d=2,3
    runs = {"boundary": 0, "interior": 0}
    for x in candidates:
        roots = list(islice(units_from(x, period), K + 2))
        first_four = roots[:K + 1]
        if len({v % r for v in first_four}) == len(first_four):
            continue
        kind = "boundary" if first_four[-1] >= period else "interior"
        runs[kind] += 1
        previous = x - 1
        while gcd(previous, period) != 1:
            previous -= 1
        bins = [0] * (K + 1)
        missing_patterns = set()
        for start in range(previous + 1, x + 1):
            carry = {v for v in full_record(start, old_period, q) if v % q}
            missing = full_record(start, period, r) - carry
            if details:
                missing_patterns.add(tuple(sorted(v - x for v in missing)))
            # Truncation commutes with the union of the answer prefixes.
            if width is not None:
                missing = {v for v in missing if v < start + width}
            d = len(missing)
            assert d <= K
            bins[d] += 1
        for d in (2, 3):
            counts[kind][d - 2] += bins[d]
        if details:
            print(f"  {kind}: first_five={roots} starts={previous+1}..{x} bins={bins} "
                  f"long_missing_relative_to_first={sorted(missing_patterns)}")
    print(f"N={period} q={q} r={r} thin={len(candidates)} "
          f"runs(boundary,interior)={runs['boundary']},{runs['interior']} "
          f"boundary(d=2,3)={tuple(counts['boundary'])} "
          f"interior(d=2,3)={tuple(counts['interior'])}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--q", nargs="+", type=int, choices=PRIMES[2:-1],
                        default=(17, 19, 23, 29, 31), help="last prime of middle wheel")
    parser.add_argument("--width", type=int, help="window width (default: stabilized)")
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    if args.width is not None and args.width < 1:
        parser.error("window width must be positive")
    for q in args.q:
        audit(q, args.width, args.details)


if __name__ == "__main__":
    main()
