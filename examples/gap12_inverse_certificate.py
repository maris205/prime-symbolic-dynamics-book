"""Exact inverse-branch bounds for the conditional six- and twelve-step returns."""

from fractions import Fraction
from math import isqrt
from typing import NamedTuple

from first_return_laws import exp_interval


UNIT = 10**12
RADIUS = 55 * UNIT // 100


class Box(NamedTuple):
    lo: int
    hi: int


ZERO = Box(0, 0)
ONE = Box(UNIT, UNIT)


def point(x):
    return Box(x, x)


def negative(x):
    return Box(-x.hi, -x.lo)


def plus(x, y):
    return Box(x.lo + y.lo, x.hi + y.hi)


def minus(x, y):
    return plus(x, negative(y))


def times(x, y):
    values = [a * b for a in x for b in y]
    return Box(min(values) // UNIT, -(-max(values) // UNIT))


def quotient(x, y):
    assert y.lo > 0 or y.hi < 0
    lows = [a * UNIT // b for a in x for b in y]
    highs = [-((-a * UNIT) // b) for a in x for b in y]
    return Box(min(lows), max(highs))


def square(x):
    low = 0 if x.lo <= 0 <= x.hi else min(x.lo**2, x.hi**2)
    return Box(low // UNIT, -(-max(x.lo**2, x.hi**2) // UNIT))


def sqrt_quotient(x, y):
    assert x.lo >= 0 and y.lo > 0
    low = isqrt(x.lo * UNIT**2 // y.hi)
    radicand = x.hi * UNIT**2
    high = isqrt(radicand // y.lo)
    return Box(low, high + (high * high * y.lo < radicand))


def step(x, u):
    return minus(ONE, times(u, square(x)))


class Node(NamedTuple):
    x: Box
    slope: Box


def inverse(target, u, top, with_slope):
    # On [-.55,.55], the first quadratic image is positive, so both roots
    # of a two-step equation have the same absolute value.
    bottom = minus(ONE, u)
    if target.x.hi < bottom.lo or top.hi < target.x.lo:
        return []
    assert bottom.hi < target.x.lo and target.x.hi < top.lo
    inner = sqrt_quotient(minus(ONE, target.x), u)
    x = sqrt_quotient(minus(ONE, inner), u)
    assert 0 < x.lo and x.hi < RADIUS
    slope = ZERO
    if with_slope:
        # Differentiate F_u(x)=target for frozen u. F=f_u composed with f_u.
        ux2 = times(u, square(x))
        w = minus(ONE, ux2)
        parameter_derivative = times(w, minus(times(point(3 * UNIT), ux2), ONE))
        state_derivative = times(point(4 * UNIT), times(times(u, u), times(x, w)))
        slope = quotient(minus(target.slope, parameter_derivative), state_derivative)
    return [Node(negative(x), negative(slope)), Node(x, slope)]


class Geometry(NamedTuple):
    condition: Box
    only_six: Box
    only_twelve: Box
    excess: Box
    slope_difference: Box
    cells: tuple
    edges: tuple


def geometry(u, with_slope=False):
    assert step(point(RADIUS), u).lo > 0
    top = step(step(point(RADIUS), u), u)
    origin = Node(ZERO, ZERO)
    layers = [[origin]]
    for _ in range(6):
        layers.append([z for target in layers[-1] for z in inverse(target, u, top, with_slope)])
    threshold = layers[1][1]
    # Every forward even iterate of an initial point in the conditional interval
    # stays inside the inverse search domain over the twelve steps considered.
    orbit = Box(0, threshold.x.hi)
    for _ in range(6):
        orbit = step(step(orbit, u), u)
        assert -RADIUS < orbit.lo and orbit.hi < RADIUS
    boundaries = [(origin, 0), (threshold, 1)]
    for k in (3, 6):
        for node in layers[k]:
            if node.x.hi < 0 or threshold.x.hi < node.x.lo:
                continue
            assert 0 < node.x.lo and node.x.hi < threshold.x.lo
            boundaries.append((node, k))
    boundaries.sort(key=lambda pair: pair[0].x.lo)
    signs = []
    critical = ZERO
    for k in range(1, 7):
        critical = step(step(critical, u), u)
        if k in (3, 6):
            assert critical.hi < 0 or critical.lo > 0
            signs.append(critical.hi < 0)
    only = {1: ZERO, -1: ZERO}
    slope = ZERO
    cells = []
    for (a, _), (b, level) in zip(boundaries, boundaries[1:]):
        assert a.x.hi < b.x.lo
        sign = int(signs[1]) - int(signs[0])
        cells.append(sign)
        if sign:
            only[sign] = plus(only[sign], minus(b.x, a.x))
            change = minus(b.slope, a.slope)
            slope = plus(slope, change if sign == 1 else negative(change))
        if level == 3:
            signs[0] = not signs[0]
        if level == 6:
            signs[1] = not signs[1]
    excess = quotient(minus(only[1], only[-1]), threshold.x)
    edges = tuple(node.x for node, _ in boundaries)
    return Geometry(threshold.x, only[-1], only[1], excess, slope, tuple(cells), edges)


def bounds(rows):
    return Box(min(x.lo for x in rows), max(x.hi for x in rows))


def fmt(x):
    # Render exact decimal endpoints; all printed numbers have denominator UNIT.
    def decimal(v):
        whole, fraction = divmod(abs(v), UNIT)
        return f"{'-' if v < 0 else ''}{whole}.{fraction:012d}"
    return f"[{decimal(x.lo)}, {decimal(x.hi)}]"


def report(name, parts):
    rows = [geometry(p) for p in parts]
    assert all(row.cells == rows[0].cells for row in rows)
    print(name)
    for field in ("condition", "only_six", "only_twelve", "excess"):
        print(f"  {field}: {fmt(bounds([getattr(row, field) for row in rows]))}")
    ratios = [quotient(row.only_twelve, row.only_six) for row in rows]
    print("  length ratio, twelve only / six only:", fmt(bounds(ratios)))
    for label, field in (("twelve", "only_twelve"), ("six", "only_six")):
        fractions = [quotient(getattr(row, field), row.condition) for row in rows]
        print(f"  fraction of conditional length, only {label}:", fmt(bounds(fractions)))
    largest_width = max(row.excess.hi - row.excess.lo for row in rows)
    print("  maximum width of an excess enclosure:", fmt(point(largest_width)))
    print("  signs, twelve minus six:", rows[0].cells)


def check_light_windows():
    uc_lo = Fraction("1.54368901269")
    uc_hi = Fraction("1.54368901270")
    def cubic(u):
        return ((u - 2) * u + 2) * u - 2
    assert cubic(uc_lo) < 0 < cubic(uc_hi)
    windows = ((1_000_000, 2_000_000, "13.8155", "14.5087", 1_538_449, 1_538_939),
               (4_000_000, 5_000_000, "15.2018", "15.4250", 1_539_361, 1_539_487))
    for a, b, l0, l1, u0, u1 in windows:
        l0, l1 = Fraction(l0), Fraction(l1)
        assert exp_interval(l0)[1] < a + 2 and b + 2 < exp_interval(l1)[0]
        assert Fraction(u0, 10**6) <= uc_lo - 1 / l0**2
        assert uc_hi - 1 / l1**2 < Fraction(u1, 10**6)
        # u'(t)=2/((t+2)log³(t+2)) is positive and decreasing on these windows.
        assert 12 * Fraction(2, a + 2) / l0**3 < Fraction(2, 10**8)
    return [(u0, u1) for _, _, _, _, u0, u1 in windows]


def critical_separation(parameters):
    """Rule out a tangency to the zero threshold up to the twelfth iterate."""
    current = ZERO
    for _ in range(12):
        current = step(current, parameters)
        assert current.hi < -14 * UNIT // 100 or current.lo > 14 * UNIT // 100
    print("The first twelve critical images all avoid [-0.14, 0.14].")


def attracting_reference():
    """A contracting period-22 reference inside the second light-drift window."""
    parameters = Box(1_539_448_908_000, 1_539_448_908_100)
    start = Box(-4_000_000, -500_000)
    current = start
    phases = []
    derivative_numerator = 1
    for j in range(22):
        assert current.lo > 0 or current.hi < 0
        if current.hi < 0:
            phases.append(j)
        derivative_numerator *= 2 * parameters.hi * max(abs(current.lo), abs(current.hi))
        current = step(current, parameters)
    assert start.lo < current.lo <= current.hi < start.hi
    assert 100 * derivative_numerator < 26 * UNIT**44
    assert phases == [0, 2, 12, 14, 16, 20]
    pair = [j for j in phases if (j + 2) % 22 in phases]
    six = [j for j in pair if (j + 6) % 22 in phases]
    twelve = [j for j in pair if (j + 12) % 22 in phases]
    assert (len(pair), len(six), len(twelve)) == (4, 1, 2)
    print("Period-22 image:", fmt(current), "phase counts 02/026/02,12:", 4, 1, 2)


def main():
    # A cell of width 10^-6 with padding 2*10^-8 covers any twelve successive
    # light-drift parameters starting in that cell inside either held-out window.
    step_size, padding = UNIT // 10**6, 2 * UNIT // 10**8
    broad = Box(1_538_440_000_000, 1_539_500_000_000)
    critical_separation(broad)
    attracting_reference()
    report("Any twelve parameters in the common strip", [broad])
    for name, (low, high) in zip(("First window", "Second window"), check_light_windows()):
        report(name, [Box(i * step_size, (i + 1) * step_size + padding) for i in range(low, high)])
    root_box = Box(1_543_689_012_690, 1_543_689_012_700)
    report("Frozen u_c in its certified cubic bracket", [root_box])
    cross = Box(1_543_260_550_000, 1_543_260_570_000)
    at_left = geometry(point(cross.lo))
    at_right = geometry(point(cross.hi))
    derivative = geometry(cross, with_slope=True).slope_difference
    assert at_left.excess.lo > 0 > at_right.excess.hi and derivative.hi < 0
    print("Crossover left / right normalized excess:", fmt(at_left.excess), fmt(at_right.excess))
    print("Derivative of unnormalized excess throughout the crossover bracket:", fmt(derivative))


if __name__ == "__main__":
    main()
