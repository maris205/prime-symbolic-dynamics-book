"""Enumerate the one-step refresh frequencies in Chapter 7 (Python 3.8+).

Each residue modulo M*q is one start. The first hole is fixed by that start.
The next record prepares for every second hole; it is counted once per start.
Run without arguments for the book's widths or use --widths H [H ...].
"""
from argparse import ArgumentParser
from math import gcd


STAGES = ((6, 5, 7), (30, 7, 11), (210, 11, 13), (2310, 13, 17))
K = 3


def record(offsets, prime, k=K):
    """Return the union of the first k survivors over all possible holes."""
    if k < 1:
        raise ValueError("the query length must be positive")
    needed = set()
    for hole in range(prime):
        kept = 0
        for j in offsets:
            if j % prime != hole:
                needed.add(j)
                kept += 1
                if kept == k:
                    break
    return needed


def consecutive_units(period, length):
    """Runs of unit roots, lifting the right end across a period boundary."""
    units = [j for j in range(period) if gcd(j, period) == 1]
    extended = units + [period + j for j in units[:length - 1]]
    for i in range(len(units)):
        yield extended[i:i + length]


def max_cyclic_span(period, gaps):
    return max(run[-1] - run[0] for run in consecutive_units(period, gaps + 1))


def exceptional_runs(period, prime):
    """First four units sharing any residue, with the following fifth unit."""
    return [run for run in consecutive_units(period, K + 2)
            if len({j % prime for j in run[:K + 1]}) < K + 1]


def frequencies(modulus, q, r, width):
    middle_period = modulus * q
    all_starts = [0] * (K + 1)
    at_least_four = [0] * (K + 1)
    old_phases_with_five = 0
    for phase in range(modulus):
        old = [j for j in range(width) if gcd(phase + j, modulus) == 1]
        if len(old) >= 5:
            old_phases_with_five += 1
        old_record = record(old, q)
        for start in range(phase, middle_period, modulus):
            hole = -start % q
            middle = [j for j in range(width) if gcd(start + j, middle_period) == 1]
            assert middle == [j for j in old if j % q != hole]
            carry = {j for j in old_record if j % q != hole}
            missing = record(middle, r) - carry
            count = len(missing)
            assert count <= K
            all_starts[count] += 1
            if len(middle) >= 4:
                at_least_four[count] += 1
    assert sum(all_starts) == middle_period
    return all_starts, at_least_four, old_phases_with_five


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--widths", type=int, nargs="+", default=[19, 61])
    args = parser.parse_args()
    if any(width < 1 for width in args.widths):
        parser.error("window widths must be positive")
    for modulus, q, r in STAGES:
        middle_period = modulus * q
        max_span = max_cyclic_span(middle_period, K - 1)
        saturation = max_cyclic_span(middle_period * r, K)
        collisions = exceptional_runs(middle_period, r)
        starts = [run[0] for run in collisions]
        # On these four wheels the only collision straddles the period boundary.
        assert starts == [middle_period - r]
        s = next(j for j in range(r + 1, middle_period) if gcd(j, middle_period) == 1)
        assert collisions[0] == [middle_period + t for t in (-r, -1, 1, r, s)]
        print(f"M={modulus}, q={q}, r={r}, middle max 2-gap span={max_span}, "
              f"final saturation width={saturation}")
        print(f"  four-root residue collisions: {len(starts)}, starts={starts}, s={s}")
        for width in args.widths:
            counts, eligible, old_phases_with_five = frequencies(modulus, q, r, width)
            predicted_twos = max(0, min(s - r, width - r - s))
            assert counts[2] == predicted_twos
            print(f"  H={width}: all={counts} (n={sum(counts)}), "
                  f"|A|>=4: {eligible} (n={sum(eligible)}), "
                  f"formula for d=2: {predicted_twos}")
            if width <= 2 * q:
                # Here each of the first four old offsets has a different q-residue.
                assert counts[1] == 4 * old_phases_with_five
                print(f"    short-window d=1: 4 * {old_phases_with_five} old phases")


if __name__ == "__main__":
    main()
