"""Section 6.13. Certify the language and minimal observations in window two.

Use the existing 10^-12 interval arithmetic to exclude events on parameter
cells. For the integer brackets and the ordered root lists use 10^-20 units.
No floating-point sign or tie-breaking is used in the word counts.
"""

from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import lru_cache
from math import isqrt

from first_return_laws import exp_interval
from gap12_critical_word import SPEED, SWITCH, TWO, WORD_SPLIT
from gap12_history_bounds import BAND, R, check_windows, parameter_cells
from gap12_inverse_certificate import (
    ONE, UNIT, ZERO, Box, bounds, fmt, minus, negative, point, square, step, times,
)


ENDPOINT_SWITCH = 4_867_658
OBSERVED = tuple(range(4, 25, 2))
EVEN = (2, *OBSERVED)
SCALE = 10**20
RADIUS = 54 * SCALE // 100


def event_cells():
    """Enclose every possible critical return and every boundary hit."""
    check_windows()
    # For a critical orbit starting at t, use u(t) as the clock.
    # log(1+h) <= h, t+2 >= 3999990 and log(t+2) >= 15.
    h = Fraction(23, 3_999_990)
    assert SPEED.lo * (1 + h) * (1 + h / 15)**3 <= UNIT <= SPEED.hi
    for initial, expected in ((ZERO, {22: 1, 24: -1}), (point(R), {22: 1})):
        events = {}
        for u in parameter_cells(BAND):
            x, dx, ds = initial, ONE, ZERO
            for j in range(1, 25):
                slope = negative(times(TWO, times(u, x)))
                ds = minus(times(slope, ds), times(SPEED, square(x)))
                dx = times(slope, dx)
                x = step(x, u)
                if x.lo <= 0 <= x.hi:
                    events.setdefault(j, []).append(ds)
                    if initial != ZERO:
                        assert dx.lo > 10_000 * UNIT
        assert events.keys() == expected.keys()
        for j, direction in expected.items():
            rate = bounds(events[j])
            assert rate.lo > 0 if direction > 0 else rate.hi < 0
            print(f"Start {fmt(initial)}, possible zero at step {j}, dX/ds {fmt(rate)}")


def cubic_tick():
    """Largest tick strictly below the root of u^3-2u^2+2u-2."""
    def evaluate(k):
        return ((k - 2 * SCALE) * k + 2 * SCALE**2) * k - 2 * SCALE**3

    lo, hi = SCALE, 2 * SCALE
    while hi - lo > 1:
        middle = (lo + hi) // 2
        if evaluate(middle) < 0:
            lo = middle
        else:
            hi = middle
    assert evaluate(lo) < 0 < evaluate(hi)
    return lo


UC_TICK = cubic_tick()


@lru_cache(maxsize=None)
def parameter(n):
    with localcontext() as ctx:
        ctx.prec = 32
        tick = int(Decimal(n + 2).ln() * SCALE)
    low, high = Fraction(tick - 1, SCALE), Fraction(tick + 2, SCALE)
    assert exp_interval(low)[1] < n + 2 < exp_interval(high)[0]
    return Box(UC_TICK + (-SCALE // low**2), UC_TICK + 1 - SCALE // high**2)


def forward(x, u):
    minimum = 0 if x.lo <= 0 <= x.hi else min(x.lo**2, x.hi**2)
    maximum = max(x.lo**2, x.hi**2)
    return Box(SCALE + (-u.hi * maximum // SCALE**2), SCALE - u.lo * minimum // SCALE**2)


def sign(x):
    assert x.lo > 0 or x.hi < 0
    return "+" if x.lo > 0 else "-"


def event_brackets():
    for start, horizon, first, after in (
        (0, 24, SWITCH, "-"),
        (0, 22, WORD_SPLIT, "+"),
        (RADIUS, 22, ENDPOINT_SWITCH, "+"),
    ):
        for n in (first - 1, first):
            x = point(start)
            for j in range(horizon):
                x = forward(x, parameter(n - 12 + j))
            assert (sign(x) == after) == (n == first)
            print(f"n={n}, step={horizon}, image in [{x.lo}, {x.hi}] / 10^20")


def positive_preimage(y, u):
    """Rounded outwards, with an extra upper tick even for exact squares."""
    assert y.hi < SCALE and u.lo > 0
    lo = isqrt((SCALE - y.hi) * SCALE**2 // u.hi)
    hi = isqrt((SCALE - y.lo) * SCALE**2 // u.lo) + 1
    return Box(lo, hi)


def positive_roots(parameters, horizon):
    """All roots in (0,R) with the prescribed final time and initial band."""
    targets = [point(0)]
    for j in reversed(range(horizon)):
        previous = []
        limit = RADIUS if j % 2 == 0 else SCALE
        for target in targets:
            root = positive_preimage(target, parameters[j])
            if root.lo > limit:
                continue
            assert 0 < root.lo and root.hi < limit
            previous.append(root)
            if j > 0 and j % 2 == 0:
                previous.append(negative(root))
        targets = previous
    return targets


def census(n, observed):
    """Sort the labelled cuts and flip the single changing letter at each cut."""
    parameters = [parameter(n - 12 + j) for j in range(24)]
    x = point(0)
    letters = []
    cuts = []
    for j, u in enumerate(parameters, 1):
        x = forward(x, u)
        if j in observed:
            i = len(letters)
            letters.append(sign(x))
            cuts.extend((root, i) for root in positive_roots(parameters, j))
    cuts.sort(key=lambda entry: entry[0].lo)
    last = 0
    counts = Counter(["".join(letters)])
    for root, i in cuts:
        assert last < root.lo
        last = root.hi
        letters[i] = "-" if letters[i] == "+" else "+"
        counts["".join(letters)] += 1
    assert last < RADIUS
    # Independent check at the opposite end of the partition.
    endpoint = point(RADIUS)
    end_word = []
    for j, u in enumerate(parameters, 1):
        endpoint = forward(endpoint, u)
        if j in observed:
            end_word.append(sign(endpoint))
    assert end_word == letters
    return counts


def required_mask(word, old):
    """Prove a unique minimum by single-coordinate neighbours and separation."""
    def code(w):
        return int(w.replace("+", "1").replace("-", "0"), 2)

    target = code(word)
    differences = {target ^ code(v) for v in old}
    assert 0 not in differences
    required = sum(d for d in differences if d.bit_count() == 1)
    # All single-bit differences must be read. Here they also suffice.
    assert all(d & required for d in differences)
    return format(required, f"0{len(word)}b")


def main():
    event_cells()
    event_brackets()
    # X_2=0 puts the critical orbit two steps further along the clock.
    samples = (4_000_000, 4_500_000, WORD_SPLIT - 1, 4_800_000, 4_999_999)
    expected = (
        (3376, 1722, {}, set(), None),
        (3377, 1723, {"++++---+---": 1}, {"-++++---+---"}, "011110100101"),
        (3379, 1724, {"-++++---+-+": 1, "-++++---+--": 1},
         {"+-++++---+-+", "--++++---+-+"}, "001111010011"),
        (3380, 1725, {"++++---+-+-": 1}, {"-++++---+-+-"}, "011110100110"),
        (3381, 1725, {"+++----+++-": 1}, {"++++----+++-"}, "111101011110"),
    )
    before = previous_even = None
    combined = 0
    for n, (segments, size, extra, new_even, mask) in zip(samples, expected):
        counts = census(n, OBSERVED)
        even = census(n, EVEN)
        assert sum(counts.values()) == segments and len(counts) == size
        assert len(even) == segments + 1 and all(v == 1 for v in even.values())
        assert {w[1:] for w in even} == counts.keys()
        print(f"n={n}: {segments} positive-half intervals, {size} observed words,"
              f" {2 * len(even)} full words")
        if before is not None:
            assert not before - counts
            assert dict(counts - before) == extra
            assert not previous_even - even
            assert even.keys() - previous_even.keys() == new_even
            assert counts.keys() - before.keys() == {w[1:] for w in new_even} - before.keys()
            print("  new words:", sorted(counts.keys() - before.keys()), "extra intervals:", extra)
            for word in sorted(new_even):
                assert required_mask(word, previous_even) == mask
                print("  even-time signs:", word, "unique minimal mask:", mask)
            combined |= int(mask, 2)
            print("  cumulative required positions:", format(combined, "012b"))
        before, previous_even = counts, even
    assert combined == 2**12 - 1


if __name__ == "__main__":
    main()
