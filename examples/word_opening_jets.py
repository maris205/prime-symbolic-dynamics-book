"""Section 6.13. Forward interval proof of three eleven-letter word openings.

For the first two words, the local variable is x = x_(n-12); for the third
it is Y = x_(n-10). Isolate a single active inequality in the local variable,
then transfer the third coefficient to both initial-coordinate preimages.
"""

from gap12_critical_word import SWITCH, WORD_SPLIT, at_time
from gap12_history_bounds import R, UC, check_windows
from gap12_inverse_certificate import (
    Box, ONE, UNIT, ZERO, bounds, fmt, minus, negative, plus, point, quotient,
    sqrt_quotient, square, step, times,
)


LOCAL_RADIUS = UNIT // 1000
OFFSETS = range(-12, 12)
TWO = point(2 * UNIT)


def signed(value, sign):
    return value if sign == "+" else negative(value)


def clock_ratio(t, lag, values):
    """u'(t+lag) / u'(t), with u'(t)=2 (u_c-u(t))^(3/2) / (t+2)."""
    if lag == 0:
        return ONE
    time_ratio = quotient(point((t + 2) * UNIT), point((t + lag + 2) * UNIT))
    gap_ratio = quotient(minus(UC, values[t + lag]), minus(UC, values[t]))
    return times(time_ratio, times(gap_ratio, sqrt_quotient(gap_ratio, ONE)))


def clock_speed(first, current):
    """Enclose 10^12 u'(n) for first <= n <= first+1 without losing digits."""
    gap = minus(UC, current)
    timespan = Box((first + 2) * UNIT, (first + 3) * UNIT)
    scaled = times(point(2 * UNIT**2), times(gap, sqrt_quotient(gap, ONE)))
    return quotient(scaled, timespan)


def exclude_outside(parameters, letters):
    """Every final box violates at least one letter, even with weak inequalities."""
    pending = [Box(LOCAL_RADIUS, R)]
    leaves = 0
    while pending:
        initial = pending.pop()
        x = initial
        for lag in OFFSETS:
            x = step(x, parameters[lag])
            j = lag + 1
            if j in letters and signed(x, letters[j]).hi < 0:
                leaves += 1
                break
        else:
            mid = (initial.lo + initial.hi) // 2
            assert initial.lo < mid < initial.hi
            pending.extend((Box(initial.lo, mid), Box(mid, initial.hi)))
    # The first iterate is even, so the same proof covers the negative half.
    return leaves


def check_local(parameters, letters, active):
    """All inactive letters are strict, and the active margin decreases in v=x²."""
    x = Box(-LOCAL_RADIUS, LOCAL_RADIUS)
    derivative = ZERO
    margins = []
    for lag in OFFSETS:
        u = parameters[lag]
        if lag == -12:
            derivative = negative(u)
        else:
            derivative = negative(times(times(TWO, u), times(x, derivative)))
        x = step(x, u)
        j = lag + 1
        if j == active:
            slope = signed(derivative, letters[j])
            assert slope.hi < 0
        elif j in letters:
            margins.append(signed(x, letters[j]).lo)
    assert len(margins) == 10 and min(margins) > 0
    print("  minimum inactive margin >=", fmt(point(min(margins))))
    print("  active derivative in squared local coordinate:", fmt(slope))


def forward_jet(parameters, rates, active, sign):
    """At x=0 track S = dX/ds and H = dX/dv = (d²X/dx²)/2."""
    x = ds = half_second = ratio = ZERO
    for lag in range(-12, active):
        u = parameters[lag]
        multiplier = negative(times(times(TWO, u), x))
        forcing = times(rates[lag], square(x))
        ds = minus(times(multiplier, ds), forcing)
        half_second = negative(u) if lag == -12 else times(multiplier, half_second)
        # Track -S/H before taking separate enclosures for the final S and H.
        # The common multiplier cancels from the ratio after the first step.
        assert half_second.hi < 0 or half_second.lo > 0
        ratio = plus(ratio, quotient(forcing, half_second))
        x = step(x, u)
    a = signed(ds, sign)
    d = negative(signed(half_second, sign))
    assert a.lo > 0 and d.lo > 0 and ratio.lo > 0
    direct = quotient(a, d)
    assert direct.lo <= ratio.lo <= ratio.hi <= direct.hi
    print("  A = b_s:", fmt(a), "D = -b_xx/2:", fmt(d))
    return ratio


def certify_preimages(values, parameters, ratio):
    """The new time n is t-2, and Y=x_(n-10) is the previous x_(t-12)."""
    first, last = WORD_SPLIT - 3, WORD_SPLIT - 2
    word = "-++++---+-+"
    letters = dict(zip(range(-10, 11, 2), word))
    assert letters[10] == "+"
    print(word, f"active at n+12, n in [{first}, {last}], local coordinate Y")
    print("  excluded outer boxes per half in Y:", exclude_outside(parameters, letters))
    check_local(parameters, letters, 10)

    a = Box(values[first - 12].lo, values[last - 12].hi)
    d = Box(values[first - 11].lo, values[last - 11].hi)
    intermediate = step(Box(-R, R), a)
    image = step(intermediate, d)
    assert intermediate.lo > 0 and -R < image.lo and image.hi < R
    # On J the only preimages of Y are the two signs of the radius below.
    def radius(y):
        return sqrt_quotient(minus(ONE, sqrt_quotient(minus(ONE, y), d)), a)

    chart = radius(Box(-LOCAL_RADIUS, LOCAL_RADIUS))
    assert 0 < chart.lo and chart.hi < R
    center = radius(ZERO)
    print("  |x| at Y=0:", fmt(center))
    # Y=1-d(1-ax²)². At either preimage of zero, (dY/dx)²=16ad(1-1/sqrt(d)).
    jacobian_squared = times(point(16 * UNIT), times(times(a, d), minus(ONE, sqrt_quotient(ONE, d))))
    assert jacobian_squared.lo > 0
    print("  |dY/dx|:", fmt(sqrt_quotient(jacobian_squared, ONE)))
    clock_change = bounds([clock_ratio(t, 2, values) for t in (first, last)])
    print("  du(n+2)/du(n):", fmt(clock_change))
    # The activity margin has zero Y-derivative at the contact, so the
    # displacement of the two centers contributes no first-order term.
    ratio_x = quotient(times(ratio, clock_change), jacobian_squared)
    first_parameter = Box(values[first].lo, values[last].hi)
    per_time = times(ratio_x, clock_speed(first, first_parameter))
    print("  per branch K_s:", fmt(sqrt_quotient(ratio_x, ONE)))
    print("  per branch 10^6 K_n:", fmt(sqrt_quotient(per_time, ONE)))


def certify(switch, word, active, previous):
    first = switch - 1
    letters = dict(zip(range(-8, 13, 2), word))
    assert len(word) == 11 and set(word) == {"+", "-"}
    values = {t: at_time(t) for t in range(first - 14, switch + 12)}
    parameters = {i: Box(values[first + i].lo, values[switch + i].hi) for i in OFFSETS}
    # (log u')' = -(1 + 3/log(n+2))/(n+2) is increasing, hence each
    # ratio u'(n+i)/u'(n) is monotone on the bracket (direction depends on i).
    rates = {i: bounds([clock_ratio(t, i, values) for t in (first, switch)])
             for i in OFFSETS}
    print(word, f"active at n+{active}, n in [{first}, {switch}]")
    for t in (first, switch):
        x = ZERO
        for lag in range(-12, active):
            x = step(x, values[t + lag])
        margin = signed(x, letters[active])
        print(f"  b({t},0):", fmt(margin))
        assert margin.hi < 0 if t == first else margin.lo > 0
    print("  excluded outer boxes per half:", exclude_outside(parameters, letters))
    check_local(parameters, letters, active)
    ratio = forward_jet(parameters, rates, active, letters[active])
    coefficient = sqrt_quotient(ratio, ONE)
    assert previous.lo < coefficient.lo <= coefficient.hi < previous.hi
    print("  K_s:", fmt(coefficient))
    print("  10^6 K_n:", fmt(sqrt_quotient(times(ratio, clock_speed(first, parameters[0])), ONE)))
    if switch == WORD_SPLIT:
        certify_preimages(values, parameters, ratio)


if __name__ == "__main__":
    check_windows()
    certify(SWITCH, "++++---+---", 12, Box(478_710_000_000, 478_750_000_000))
    certify(WORD_SPLIT, "++++---+-+-", 10, Box(478_910_000_000, 478_950_000_000))
