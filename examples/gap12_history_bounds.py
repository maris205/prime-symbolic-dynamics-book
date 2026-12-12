"""Section 6.11. Certified conditional probabilities after a finite driven history."""

from fractions import Fraction
from typing import NamedTuple

from gap12_inverse_certificate import (
    Box, ONE, UNIT, ZERO, bounds, fmt, geometry, minus, negative, plus,
    point, quotient, sqrt_quotient, step, times,
)
from first_return_laws import exp_interval


R = 54 * UNIT // 100
BAND = Box(1_539_361_000_000, 1_539_488_000_000)
FIRST_BAND = Box(1_538_449_000_000, 1_538_940_000_000)
UC = Box(1_543_689_012_692, 1_543_689_012_693)
MICRO = UNIT // 10**6
PADDING = 2 * UNIT // 10**8


def parameter_cells(band):
    """Each cell covers a common starting value and the next 35 increments."""
    for start in range(band.lo, band.hi, MICRO):
        yield Box(start, min(band.hi, start + MICRO + PADDING))


def check_windows():
    def cubic(v):
        return ((v - 2) * v + 2) * v - 2

    assert cubic(Fraction(UC.lo, UNIT)) < 0 < cubic(Fraction(UC.hi, UNIT))
    for band, start, stop, log_lo, log_hi in (
        (FIRST_BAND, 1_000_000, 2_000_000, "13.8154", "14.5087"),
        (BAND, 4_000_000, 5_000_000, "15.2017", "15.4250"),
    ):
        low, high = Fraction(log_lo), Fraction(log_hi)
        assert exp_interval(low)[1] < start - 24 + 2
        assert stop + 12 + 2 < exp_interval(high)[0]
        assert band.lo <= UC.lo - UNIT / low**2
        assert UC.hi - UNIT / high**2 <= band.hi
        # In the first window only the twelve steps on each side are needed.
        span = 35 if band == BAND else 23
        assert span * 2 * UNIT / ((start - 24 + 2) * low**3) < PADDING


class Segment(NamedTuple):
    left: Box
    right: Box
    width: Box


def inverse_radius(s, u):
    """Two-step inverse, clipped to [0,R] even at a critical value."""
    w = sqrt_quotient(minus(ONE, s), u)
    square_term = Box(max(0, UNIT - w.hi), max(0, UNIT - w.lo))
    radius = sqrt_quotient(square_term, u)
    return Box(min(R, radius.lo), min(R, radius.hi))


def pull(segment, u, bottom, top):
    """Pull a target interval back to the positive branch, recording its width."""
    left, right, width = segment
    if right.hi <= bottom.lo or left.lo >= top.hi:
        return None
    low = inverse_radius(left, u)
    high = inverse_radius(right, u)
    gap = Box(max(0, high.lo - low.hi), high.hi - low.lo)
    if not gap.hi:
        return None
    if left.lo >= bottom.hi and right.hi <= top.lo and low.lo + high.lo > 0:
        # F(high) - F(low) = ad (high-low)(high+low)(w_low+w_high).
        # Divide the known width, avoiding cancellation of close inverse end points.
        wl = sqrt_quotient(minus(ONE, left), u)
        wr = sqrt_quotient(minus(ONE, right), u)
        divisor = times(times(u, u), times(plus(high, low), plus(wl, wr)))
        if divisor.lo > 0:
            derived = quotient(width, divisor)
            gap = Box(max(gap.lo, derived.lo), min(gap.hi, derived.hi))
    assert 0 <= gap.lo <= gap.hi
    return Segment(low, high, gap)


def quadratic_mass(branch):
    """Integral of 1/2 + 3 x^2/(2R^2) over a positive inverse interval."""
    left, right, width = branch
    squares = plus(plus(times(left, left), times(left, right)), times(right, right))
    scale = times(point(R), point(R))
    factor = plus(ONE, quotient(squares, scale))
    return times(times(point(UNIT // 2), width), factor)


def lengths(u, targets, depth, weighted):
    """Positive-half preimage lengths. Evenness gives the other half for free."""
    bottom = minus(ONE, u)
    top = step(step(point(R), u), u)
    assert -R <= bottom.lo and top.hi <= R and step(point(R), u).lo > 0
    # Read the past backwards. A positive sign is 0, a negative sign is 1.
    # The last five signs ++++- (backwards) have code 1 at level five.
    targets = [(interval, 0) for interval in targets]
    for k in range(1, depth + 1):
        next_targets = []
        regular = critical = ZERO
        for target, code in targets:
            branch = pull(target, u, bottom, top)
            if branch is not None:
                mass = quadratic_mass(branch) if weighted else branch.width
                if k == 6 and code == 1:
                    critical = plus(critical, mass)
                else:
                    regular = plus(regular, mass)
                if k < depth:
                    reflected = Segment(negative(branch.right), negative(branch.left), branch.width)
                    next_targets.append((branch, 2 * code))
                    next_targets.append((reflected, 2 * code + 1))
        targets = next_targets
        yield regular, critical


class Masses(NamedTuple):
    condition: Box
    only_twelve: Box
    only_six: Box
    contrast: Box
    gain: Box


def history(u, depth, split=None, weighted=False):
    data = geometry(u)
    targets = {0: [Segment(negative(data.condition), ZERO, data.condition)], 1: [], -1: []}
    for sign, a, b in zip(data.cells, data.edges, data.edges[1:]):
        if sign:
            targets[sign].append(Segment(negative(b), negative(a), minus(b, a)))
    series = [lengths(u, targets[sign], depth, weighted) for sign in (0, 1, -1)]
    for k, row in enumerate(zip(*series), 1):
        condition, twelve, six = (plus(*parts) for parts in row)
        contrast = quotient(minus(twelve, six), condition)
        if k == 6 and split is not None:
            (c, cb), (p, pb), (m, mb) = row
            assert mb == ZERO
            rest = quotient(minus(p, m), c)
            split.append((quotient(cb, condition), quotient(pb, cb), rest, minus(contrast, rest)))
        yield Masses(quotient(condition, point(R)), quotient(twelve, condition),
                     quotient(six, condition), contrast, minus(contrast, data.excess))


def check_mass_bounds():
    check_windows()
    arbitrary = list(history(BAND, 6))[-1]
    print("Arbitrary parameters, k=6:", *(fmt(x) for x in arbitrary))
    assert arbitrary.gain.lo > 9_200_000_000
    assert arbitrary.only_twelve.lo > 295_700_000_000 and arbitrary.only_six.hi < 229_200_000_000
    assert geometry(BAND).excess.hi < 62_700_000_000
    split = []
    proofs = [list(history(u, 12, split)) for u in parameter_cells(BAND)]
    print("k, condition, twelve only, six only, contrast, gain over uniform geometry")
    rows = [Masses(*(bounds(field) for field in zip(*row))) for row in zip(*proofs)]
    for k, z in enumerate(rows, 1):
        print(k, *(fmt(field) for field in z))
    assert rows[0].gain.hi < -2_500_000_000
    assert min(z.gain.lo for z in rows[1:]) > 2_800_000_000
    assert min(z.gain.lo for z in rows[5:]) > 15_300_000_000
    assert min(z.only_twelve.lo for z in rows[5:]) > 304_700_000_000
    assert max(z.only_six.hi for z in rows[5:]) < 243_200_000_000
    assert rows[5].contrast.lo > 83_400_000_000
    assert rows[5].gain.lo > 25_000_000_000
    print("k=6: P(B|C), Delta in B, Delta outside B, Delta minus Delta outside B")
    share, inside, outside, increase = (bounds(field) for field in zip(*split))
    print(*(fmt(field) for field in (share, inside, outside, increase)))
    assert 70_800_000_000 < share.lo and share.hi < 82_400_000_000
    assert 66_240_000_000 < outside.lo and outside.hi < 66_410_000_000
    assert increase.lo > 17_090_000_000


if __name__ == "__main__":
    check_mass_bounds()
