"""Certify the four positive signs and the opening of the central interval in §6.11."""

from fractions import Fraction
from math import log

from first_return_laws import exp_interval
from gap12_history_bounds import (
    BAND, FIRST_BAND, R, UC, check_windows, history, inverse_radius, parameter_cells,
)
from gap12_inverse_certificate import (
    Box, ONE, UNIT, ZERO, bounds, fmt, geometry, minus, negative, plus, point, quotient,
    sqrt_quotient, square, step, times,
)


SWITCH = 4_250_736
WORD_SPLIT = 4_672_435
# s = u(n). This encloses d u(n+i)/ds, -12 <= i <= 11, throughout W2.
SPEED = Box(999_980_000_000, 1_000_020_000_000)
LOCAL = Box(1_539_396_170_000, 1_539_396_220_000)
SPLIT_LOCAL = Box(1_539_448_890_000, 1_539_448_930_000)
SMALL = 11 * UNIT // 1000
TWO = point(2 * UNIT)


def at_time(t):
    """Use the floating log only to propose two rational bounds, then prove both."""
    guess = int(log(t + 2) * UNIT)
    low, high = Fraction(guess - 1, UNIT), Fraction(guess + 2, UNIT)
    assert exp_interval(low)[1] < t + 2 < exp_interval(high)[0]
    return Box(UC.lo + (-UNIT // low**2), UC.hi - (UNIT // high**2))


def exact_switch_bracket(switch, horizon, local):
    values = {j: at_time(j) for j in range(switch - 13, switch + 12)}
    assert all(local.lo < v.lo <= v.hi < local.hi for v in values.values())
    for n in (switch - 1, switch):
        x = ZERO
        for j in range(n - 12, n + horizon):
            x = step(x, values[j])
        print(n, "u(n):", fmt(values[n]), f"x(n+{horizon}) from x(n-12)=0:", fmt(x))
        positive_side = n < switch if horizon == 12 else n >= switch
        if positive_side:
            assert x.lo > 0
        else:
            assert x.hi < 0


def critical_data(x, u):
    """Track y=-x_n and its derivative with respect to v=x_(n-12)^2."""
    value = step(x, u)
    derivative = negative(u)
    for j in range(2, 13):
        derivative = negative(times(times(TWO, u), times(value, derivative)))
        value = step(value, u)
        if j == 2:
            assert value.hi < 0
        if j in (4, 6, 8, 10):
            assert value.lo > 0
    return negative(value), negative(derivative)


def orbit_derivative(x, dx, u, horizon=12):
    """Enclose a finite orbit and a directional derivative along the schedule."""
    ds = ZERO
    for j in range(1, horizon + 1):
        factor = negative(times(times(TWO, u), x))
        ds = minus(times(factor, ds), times(SPEED, square(x)))
        dx = times(factor, dx)
        x = step(x, u)
        if j == 6:
            at_six = x
    return at_six, x, dx, ds


def opening_speed(u, edge, horizon=12):
    # Both edges have a positive six-step value. At the ten-step root the
    # orbit decreases in the input magnitude; at the twelve-step root it increases.
    at_six, final, dx, ds = orbit_derivative(edge, ONE, u, horizon)
    assert at_six.lo > 0 and final.lo <= 0 <= final.hi
    assert dx.lo > 0 if horizon == 12 else dx.hi < 0
    edge_speed = quotient(negative(ds), dx)
    _, _, _, past_speed = orbit_derivative(ZERO, ZERO, u)
    return minus(edge_speed, negative(past_speed))


def tenth_edge(u):
    """The zero of x_(n+10) inside the nearer twelve-only component."""
    target = ZERO
    top = step(step(point(R), u), u)
    for sign in (-1, 1, -1, -1, 1):
        assert UNIT - u.lo < target.lo and target.hi < top.lo
        radius = inverse_radius(target, u)
        assert 0 < radius.lo <= radius.hi < R
        target = radius if sign == 1 else negative(radius)
    return target


def check_suffix():
    # Four consecutive positive even-time symbols force the preceding negative
    # sign under C. Pull the lowest possible x_n back through those four positives.
    for u in (FIRST_BAND, BAND):
        lower = negative(geometry(u).condition)
        for _ in range(5):
            lower = inverse_radius(lower, u)
        upper = step(step(point(R), u), u)
        assert upper.hi < 533_000_000_000 < 538_000_000_000 < lower.lo
        print("Upper image vs required absolute value at n-10:", fmt(upper), fmt(lower))
    # A whole interval survives the last three positives but belongs to E-.
    x = Box(368_780_000_000, 368_783_000_000)
    for j in range(2, 25, 2):
        x = step(step(x, BAND), BAND)
        if j in (6, 8, 10, 24):
            assert x.lo > 0
        if j in (4, 12, 14, 18):
            assert x.hi < 0
    # Exclusion of E- needs no slow variation in the second band.
    any_center, _ = critical_data(ZERO, BAND)
    data = geometry(BAND)
    assert data.cells[13:] == (0, 1, 0, 1, 0)
    assert data.edges[13].hi < 276_000_000_000 < 285_000_000_000 < any_center.lo
    assert any_center.hi < data.edges[16].lo
    for idx in (14, 16):
        y = Box(data.edges[idx].lo, data.edges[idx + 1].hi)
        for j in (2, 4, 6, 8):
            y = step(step(y, BAND), BAND)
            if j in (2, 4):
                assert y.hi < 0
            if j == 6:
                assert y.lo > 0
        if idx == 14:
            assert y.hi < -198_000_000_000
        else:
            assert y.lo > 197_000_000_000


def check_past_word():
    # In W1, the smallest reachable y on this past word already exceeds t.
    first_margins = []
    for u in parameter_cells(FIRST_BAND):
        center, _ = critical_data(ZERO, u)
        first_margins.append(minus(center, geometry(u).condition))
    print("W1: y(0)-t:", fmt(bounds(first_margins)))
    assert bounds(first_margins).lo > 0
    # In W2 this word starts with the critical orbit at radius zero and
    # extends past the conditional cutoff by radius .011.
    _, derivative = critical_data(Box(0, SMALL), BAND)
    far, _ = critical_data(point(SMALL), BAND)
    assert far.lo > geometry(BAND).condition.hi
    print("W2: partial y/partial v:", fmt(derivative), "y(.011^2):", fmt(far))
    centers = []
    speeds = []
    split_speeds = []
    for u in parameter_cells(BAND):
        data = geometry(u)
        center, _ = critical_data(ZERO, u)
        centers.append(center)
        # Above .276 the only nonzero cells are positive. The inner one
        # ends at edge 15 and the outer one starts beyond .31.
        assert data.cells[13:] == (0, 1, 0, 1, 0)
        assert data.edges[13].hi < 276_000_000_000
        assert data.edges[14].hi < center.lo and center.hi < 310_000_000_000
        assert data.edges[15].hi < 310_000_000_000 < data.edges[16].lo
        speeds.append(opening_speed(u, data.edges[15]))
        split = tenth_edge(u)
        assert data.edges[14].hi < split.lo <= split.hi < data.edges[15].lo
        split_speeds.append(opening_speed(u, split, 10))
    speed = bounds(speeds)
    print("W2: y(0):", fmt(bounds(centers)), "derivative of edge minus y(0):", fmt(speed))
    assert 145 * UNIT < speed.lo and speed.hi < 153 * UNIT
    other = bounds(split_speeds)
    print("W2: derivative of ten-step edge minus y(0):", fmt(other))
    assert 145 * UNIT < other.lo and other.hi < 153 * UNIT
    radius_coefficient = sqrt_quotient(speed, derivative)
    print("W2: radius / sqrt(s-s*):", fmt(radius_coefficient))
    assert 440_000_000_000 < radius_coefficient.lo and radius_coefficient.hi < 560_000_000_000


def check_singularity():
    # No shorter critical return, and no event endpoint on the boundary.
    critical, endpoint = ZERO, point(R)
    for j in range(1, 25):
        critical, endpoint = step(critical, LOCAL), step(endpoint, LOCAL)
        if j < 24:
            assert critical.hi < 0 or critical.lo > 0
        if j in (12, 14, 18, 24):
            assert endpoint.hi < 0 or endpoint.lo > 0
    speed = opening_speed(LOCAL, geometry(LOCAL).edges[15])
    _, derivative = critical_data(ZERO, LOCAL)
    leading = sqrt_quotient(speed, derivative)
    print("Square-root coefficient at the crossing:", fmt(leading))
    assert 478_710_000_000 < leading.lo and leading.hi < 478_750_000_000
    speed = opening_speed(SPLIT_LOCAL, tenth_edge(SPLIT_LOCAL), 10)
    _, derivative = critical_data(ZERO, SPLIT_LOCAL)
    second = sqrt_quotient(speed, derivative)
    print("Square-root coefficient at the ten-step split:", fmt(second))
    assert 478_910_000_000 < second.lo and second.hi < 478_950_000_000


def calendar_blocks(width, weighted=False):
    """Common parameter enclosure for all 24 steps and all n in an equal block."""
    assert 1_000_000 % width == 0
    # In W2 one increment of u is at most 144 * 10^-12.
    assert 2 * UNIT < 144 * (4_000_000 - 12 + 2) * Fraction("15.2017")**3
    for left in range(4_000_000, 5_000_000, width):
        start = at_time(left - 12)
        u = Box(start.lo, start.hi + 144 * (width + 22))
        assert BAND.lo <= u.lo <= u.hi <= BAND.hi
        split = []
        data = list(history(u, 6, split, weighted))[-1]
        yield left, u, data, split[0]


def pooled_six(weighted=False):
    """Pool unconditioned masses over the integer window before taking ratios."""
    total_c = total_p = total_m = outside_c = outside_diff = ZERO
    marked_c = marked_diff = ZERO
    for _, _, data, (share, inside, rest, _) in calendar_blocks(1000, weighted):
        c = data.condition
        total_c = plus(total_c, c)
        total_p = plus(total_p, times(c, data.only_twelve))
        total_m = plus(total_m, times(c, data.only_six))
        unmarked = times(c, minus(ONE, share))
        outside_c = plus(outside_c, unmarked)
        outside_diff = plus(outside_diff, times(unmarked, rest))
        marked = times(c, share)
        marked_c = plus(marked_c, marked)
        marked_diff = plus(marked_diff, times(marked, inside))
    contrast = quotient(minus(total_p, total_m), total_c)
    rest = quotient(outside_diff, outside_c)
    interior = quotient(marked_diff, marked_c)
    print("Quadratic law" if weighted else "Uniform law")
    print("Pooled over W2, k=6: twelve only, six only, contrast, outside, uplift")
    print(*(fmt(x) for x in (quotient(total_p, total_c), quotient(total_m, total_c),
                             contrast, rest, minus(contrast, rest))))
    print("B share, contrast inside B:", fmt(quotient(marked_c, total_c)), fmt(interior))
    if weighted:
        assert 83_490_000_000 < contrast.lo and contrast.hi < 83_570_000_000
    else:
        assert 100_400_000_000 < contrast.lo and contrast.hi < 100_520_000_000
        empirical = quotient(point(17_816 * UNIT), point(345_637 * UNIT))
        reweighted = plus(times(empirical, interior), times(minus(ONE, empirical), rest))
        assert 89_140_000_000 < reweighted.lo and reweighted.hi < 89_228_000_000
        print("Replace just the B share by the historical sample share:", fmt(reweighted))


def main():
    check_windows()
    relative = Fraction(12, 4_000_000 + 2 - 12)
    # Both ratios (n+2)/(n+i+2) and log(n+2)/log(n+i+2) and their
    # reciprocals are <= 1 + relative by the mean-value theorem.
    assert SPEED.lo * (1 + relative)**4 < UNIT
    assert UNIT * (1 + relative)**4 < SPEED.hi
    check_suffix()
    check_past_word()
    exact_switch_bracket(SWITCH, 12, LOCAL)
    exact_switch_bracket(WORD_SPLIT, 10, SPLIT_LOCAL)
    check_singularity()
    pooled_six()
    pooled_six(weighted=True)


if __name__ == "__main__":
    main()
