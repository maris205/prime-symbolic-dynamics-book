"""Uniform K_1 signs for both schedules on sqrt(60/61) <= u <= 1.

Every grid cell is evaluated as a closed interval, including its interior.
All bounds use directed integers. Python 3.10+, standard library and the
sibling examples.
"""

from collections import Counter
from math import ceil, isqrt

from henon_gap_kernel import DEN, finite, stencil, tail
from henon_sieve_local_certificate import D, log_ratio, stretch
from henon_twin_multiplier import display


N = 20
GRID = 10000


def translated_words():
    """Align the first one of each word with group zero in a zero background."""
    k = N+2
    terms = {1: Counter(), 3: Counter()}  # single 1 or adjacent 11
    for word, weight in stencil(k, 1).items():
        if weight:
            start = k-word.bit_length()
            shape = word//(word & -word)
            # The two central raw indices were k and k+1. Preceding zeros
            # have no effect on the phase entering the first one.
            for j in (k-2*start, k+1-2*start):
                terms[shape][j] += weight
    return terms


def advance(left, center, right, l, h):
    """State (10*c, D*y, D*t), t=u*r. Here l/GRID <= u <= h/GRID."""
    a, y, _ = center
    low = left[1][0]+right[1][0]
    high = left[1][1]+right[1][1]
    lo = isqrt((GRID*D-max(l*high, h*high))*10*D//(GRID*a))
    hi = isqrt((GRID*D-min(l*low, h*low))*10*D//(GRID*a))+1
    assert 0 < lo <= hi
    x = (lo, hi) if y[0] > 0 else (-hi, -lo)
    # stretch returns 5D*g with g=-2*c*y-t. Then t_new=u^2/g_left.
    p, q = stretch(*left)
    v, w = (l, h) if p > 0 else (h, l)
    low = (5*D*D*v*v)//(GRID*GRID*q)
    high = -((-5*D*D*w*w)//(GRID*GRID*p))
    assert low <= high
    return a, x, (low, high)


def response(shape, weights, driven, phase, l, h):
    """Evaluate all translated centers on one finite dependency cone."""
    symbols = (phase, -phase) if shape == 1 else (phase, -phase, -phase, phase)
    origin = min(weights)
    states = []
    for j in range(origin-N, max(weights)+N+1):
        sign = symbols[j] if 0 <= j < len(symbols) else -1
        a = 59 if driven and shape == 3 and j == 2 else 60
        states.append((a, (sign*D//2,)*2, (0, 0)))
    for _ in range(N):
        states = [advance(states[j-1], states[j], states[j+1], l, h)
                  for j in range(1, len(states)-1)]
    lo = hi = 0
    for j, weight in weights.items():
        p, q = stretch(*states[j-origin])
        if q < 0:
            p, q = -q, -p
        a, b = log_ratio(p)[0], log_ratio(q)[1]
        lo += min(weight*a, weight*b)
        hi += max(weight*a, weight*b)
    return lo, hi


def difference(shape, weights, driven, l, h):
    a, b = response(shape, weights, driven, 1, l, h)
    c, d = response(shape, weights, driven, -1, l, h)
    return a-d, b-c


def cell(terms, l, h):
    a, b = difference(1, terms[1], False, l, h)
    c, d = difference(3, terms[3], False, l, h)
    e, f = difference(3, terms[3], True, l, h)
    # In the comparison at the same u, singleton contributions cancel.
    return (a+c, b+d), (a+e, b+f), (e-d, f-c)


def main():
    assert N % 2 == 0
    terms = translated_words()
    # The translated calculation agrees exactly with the original word sum.
    _, endpoint, _ = cell(terms, GRID, GRID)
    assert endpoint == finite(N, 1)
    first = isqrt(60*GRID**2//61)
    assert 61*first**2 <= 60*GRID**2 < 61*(first+1)**2
    cells = [cell(terms, l, l+1) for l in range(first, GRID)]
    error = ceil(DEN*tail(N))
    print(f"n={N}, {len(cells)} closed cells covering [{first}/{GRID}, 1]")
    print("tail bounded by", display((0, error), DEN, 15))
    for i, name in enumerate(("constant", "adjacent pair")):
        lo = min(values[i][0] for values in cells)-error
        hi = max(values[i][1] for values in cells)+error
        assert lo <= hi < 0
        print(name, "K_1", display((lo, hi), DEN, 15))
    lo = min(values[2][0] for values in cells)-2*error
    hi = max(values[2][1] for values in cells)+2*error
    print("pair - constant", display((lo, hi), DEN, 15))
    assert 0 < lo <= hi


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    main()
