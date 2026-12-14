"""Two lifts of 0011 have different expanding multipliers for H_6.

H_6(x,y)=(1-6*x*x-y,x). For the four-box coding of section 6.17,
the bi-infinite periodic signs select a unique periodic orbit there.
This certificate uses integer interval arithmetic. It encloses that
orbit and its derivative trace without choosing a floating point root.
It also checks minimality among paired lifts of the same least raw
period, ordered by the number n of two-step groups in a return.

Run with Python 3.10+ and no external dependencies.
"""

from itertools import product
from math import isqrt


D = 10**30
STEPS = 64
RAW = {"O": "--", "A": "+-", "B": "-+"}


def lift(bits, rule, phase):
    initial = phase
    groups = []
    for bit in bits:
        groups.append("O" if bit == "0" else "AB"[phase])
        if rule == "I" or bit == "1":
            phase ^= 1
    return "".join(groups), phase == initial


def raw(groups):
    return "".join(RAW[ch] for ch in groups)


def period(word):
    return next(k for k in range(1, len(word)+1) if word == word[k:] + word[:k])


def check_shorter():
    """A nonzero word must close its phase to give an n-group return.

    Equal-period mates below four groups are cyclic rotations. Their
    derivative traces agree by cyclicity and uniqueness in the boxes.
    A constant zero word has only one orbit lift and is excluded.
    """
    rotations = unequal_periods = 0
    for rule in ("I", "II"):
        for n in range(1, 4):
            for bits in product("01", repeat=n):
                if "1" not in bits:
                    continue
                first, closes = lift(bits, rule, 0)
                second, other_closes = lift(bits, rule, 1)
                assert closes == other_closes
                if not closes:
                    continue
                s, t = raw(first), raw(second)
                if period(s) != period(t):
                    unequal_periods += 1
                    continue
                assert t in s + s
                rotations += 1
    print("n<4: rotations =", rotations, "unequal raw periods =", unequal_periods)


def enclose(signs):
    """Synchronous signed square root iteration in units of 1/D."""
    n = len(signs)
    assert all(signs[j] != "+" or signs[(j+2) % n] != "+" for j in range(n))
    lo, hi = D // 3, 5 * D // 8
    box = [(lo, hi) if s == "+" else (-hi, -lo) for s in signs]
    for _ in range(STEPS):
        result = []
        for j, sign in enumerate(signs):
            left, right = box[j-1], box[(j+1) % n]
            lower = (D - left[1] - right[1]) * D
            upper = (D - left[0] - right[0]) * D
            assert 0 < lower <= upper
            # isqrt(floor(z)) = floor(sqrt(z)) for nonnegative z.
            a, b = isqrt(lower // 6), isqrt(upper // 6) + 1
            if sign == "-":
                a, b = -b, -a
            a, b = max(a, box[j][0]), min(b, box[j][1])
            assert a <= b
            result.append((a, b))
        box = result
    return box


def multiply(a, b):
    products = [i*j for i in a for j in b]
    return min(products), max(products)


def trace(box):
    """Left-multiply by [[-12*x_j,-1],[1,0]] in time order.

    All four entries share denominator D**j before step j. No rounding
    is needed during matrix multiplication.
    """
    a, b, c, d = (1, 1), (0, 0), (0, 0), (1, 1)
    for lo, hi in box:
        m = (-12*hi, -12*lo)
        ma, mb = multiply(m, a), multiply(m, b)
        a, b, c, d = (
            (ma[0] - D*c[1], ma[1] - D*c[0]),
            (mb[0] - D*d[1], mb[1] - D*d[0]),
            (D*a[0], D*a[1]),
            (D*b[0], D*b[1]),
        )
    return a[0] + d[0], a[1] + d[1]


def display(interval, denominator, places=9):
    """Outward decimal bounds using only integers, including for negatives."""
    scale = 10**places

    def decimal(x):
        whole, part = divmod(abs(x), scale)
        return f"{'-' if x < 0 else ''}{whole}.{part:0{places}d}"

    low, high = interval
    a = low * scale // denominator
    b = -((-high * scale) // denominator)
    return f"[{decimal(a)}, {decimal(b)}]"


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    check_shorter()
    bits = "0011"
    groups = ("OOAB", "OOBA")
    for rule in ("I", "II"):
        for phase in (0, 1):
            assert lift(bits, rule, phase) == (groups[phase], True)
    assert raw(groups[1]) not in raw(groups[0]) * 2
    denominator = D**8
    traces = []
    for code in groups:
        signs = raw(code)
        assert period(bits) == period(code) == 4 and period(signs) == 8
        box = enclose(signs)
        value = trace(box)
        traces.append(value)
        print(f"{bits} -> {code} -> {signs}, group period 4, raw period 8")
        for j, interval in enumerate(box):
            print(f"  x[{j}] in {display(interval, D)}")
        print("  tr(DH_6^8) in", display(value, denominator))
    first, second = traces
    assert 2 * denominator < first[0] <= first[1] < second[0] <= second[1]
    # det DH_6 = 1. For trace t>2 the expanding eigenvalue
    # (t+sqrt(t*t-4))/2 increases strictly with t.
    print("Both lifts have positive hyperbolic trace; the second is larger.")


if __name__ == "__main__":
    main()
