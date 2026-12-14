"""Certified tail ratios of the two-site kernel, u=1, odd-lattice d>=2.

The constant and adjacent-pair schedules agree on these configurations.
All enclosures use directed integer operations, including the logarithm,
the background multiplier and the infinite-depth truncation error.
Python 3.10+; standard library and the sibling examples. Run without -O.
"""

from fractions import Fraction as F
from math import ceil, isqrt, prod

from henon_gap_kernel import DEN, finite, tail
from henon_twin_multiplier import display


DISTANCES = (*range(2, 13), 16, 20, 24, 32, 40)
BITS = 6*(max(DISTANCES)+1)+90
D = 1 << BITS
D2 = D*D


def depth(d):
    return 6*d+64


def step(left, center, right):
    """State (lo y, hi y, lo g, hi g) in units 1/D. See section 12.13."""
    lo = isqrt(((D-left[1]-right[1]) << BITS)//6)
    hi = isqrt(((D-left[0]-right[0]) << BITS)//6)+1
    assert 0 < lo <= hi
    if center[0] < 0:
        lo, hi = -hi, -lo
    # g'_j = -12*y'_j - 1/g_{j-1}. Negative reciprocal is increasing.
    a = -12*hi + (-D2)//left[2]
    b = -12*lo - D2//left[3]
    assert a <= b and (a > 0 or b < 0)
    return lo, hi, a, b


def interior(row):
    return [step(row[j-1], row[j], row[j+1]) for j in range(1, len(row)-1)]


def backgrounds(n):
    """All-negative state and single positive at 0, at depths 0..n."""
    minus = (-D//2, -D//2, 6*D, 6*D)
    plus = (D//2, D//2, -6*D, -6*D)
    bg = [minus]
    single = [[plus]]
    for _ in range(n):
        pad = [bg[-1]]*2
        single.append(interior(pad+single[-1]+pad))
        bg.append(step(*([bg[-1]]*3)))
    return bg, single


def abs_product(row):
    lo = prod(min(abs(s[2]), abs(s[3])) for s in row)
    hi = prod(max(abs(s[2]), abs(s[3])) for s in row)
    assert 0 < lo <= hi
    return lo, hi


def interaction(n, gap, bg, single):
    """Enclose the product P_gap[n] of the two-positive interaction.

    The two cones overlap at raw centers j in [gap-t,t] after t steps.
    Otherwise the interaction multiplier is exactly one. Keep only the
    overlap and read its two-site halo on each side from the single orbit.
    """
    assert 3 <= gap <= 2*n-1 and gap % 2 == 1
    pair = []
    for t in range((gap+1)//2, n+1):
        s = single[t-1]  # centered at j=t-1 in the list
        i = 2*t-1-gap
        pair = interior(s[gap-2:gap]+pair+s[i:i+2])
        assert len(pair) == 2*t-gap+1
    # P = product |g_j({0,gap}) g_j(empty) / (g_j({0}) g_j({gap}))|.
    a, b = abs_product(pair)
    c, e = abs_product([bg[n]])
    f, g = abs_product(single[n][gap:])
    h, k = abs_product(single[n][:-gap])
    return (a*c**len(pair), g*k), (b*e**len(pair), f*h)


def arctanh(x, upward):
    """Directed bounds for D*atanh(x/D), using positive odd powers."""
    assert 0 < x < D//8
    power, value, j = x, 0, 1
    while power > 1:
        if upward:
            value += (power+j-1)//j
            power = (power*x*x+D2-1) >> (2*BITS)
        else:
            value += power//j
            power = (power*x*x) >> (2*BITS)
        j += 2
    # First omitted upper power <=1. Tail <=1/(1-(1/8)^2)<2.
    return value+2 if upward else value


def kernel(n, d, bg, single):
    """For d>=2, 2*K_d[n] = log(P_{2d+1}[n]/P_{2d-1}[n]).

    The positive signs of the two lifts sit at (0,2d+1) or (1,2d).
    In the sum of triples of words in section 12.17 the single-site
    subtractions supply the two factors in the denominator of P.
    The raw centers run from 2d-n through n+3, covering both overlaps.
    """
    small = interaction(n, 2*d-1, bg, single)
    large = interaction(n, 2*d+1, bg, single)
    endpoints = []
    for side in (0, 1):
        a, b = large[side]
        c, e = small[1-side]
        num, den = a*e, b*c
        # Half the log of num/den is atanh((num-den)/(num+den)).
        x = ((num-den) << BITS) + (num+den-1 if side else 0)
        endpoints.append(arctanh(x//(num+den), side))
    lo, hi = endpoints
    assert 0 < lo <= hi
    return lo, hi


def multiplier():
    """lambda = 1 + sqrt(7) + sqrt((1 + sqrt(7))^2 - 1)."""
    a = D+isqrt(7*D2)
    b = a+1
    return F(a+isqrt(a*a-D2), D), F(b+isqrt(b*b-D2)+1, D)


def normalized(d, bounds, lam):
    """C_d = K_d lambda^(2d-1) / (d (1-lambda^(-2)))."""
    a, b = bounds
    x, y = lam
    return a*x**(2*d-1)/(d*(1-y**-2)), b*y**(2*d-1)/(d*(1-x**-2))


def show(bounds, digits=14):
    a, b = bounds
    assert a <= b
    scale = 10**digits
    return display((int(a*scale//1), ceil(b*scale)), scale, digits)


def main():
    selected = set(DISTANCES) | {d+1 for d in DISTANCES}
    bg, single = backgrounds(depth(max(selected)))
    # Compare two independent constructions of the finite stencil.
    for d in (2, 3, 8):
        a, b = kernel(20, d, bg, single)
        c, e = finite(20, d)
        assert max(a*DEN, c*D) <= min(b*DEN, e*D)
    bounds = {}
    for d in sorted(selected):
        n = depth(d)
        a, b = kernel(n, d, bg, single)
        error = ceil(D*tail(n))
        assert a > error
        bounds[d] = F(a-error, D), F(b+error, D)
    lam = multiplier()
    print(f"binary scale 2^{BITS}; n(d)=6*d+64; finite stencil check passed")
    print("lambda  ", show(lam, 18))
    print("lambda^-2", show((lam[1]**-2, lam[0]**-2), 18))
    print(" d   K_(d+1)/K_d                          C_d"
          "                                    (d+1)C_(d+1) - d*C_d")
    for d in DISTANCES:
        a, b = bounds[d]
        c, e = bounds[d+1]
        ratio = c/b, e/a
        x, y = normalized(d, bounds[d], lam)
        u, v = normalized(d+1, bounds[d+1], lam)
        # A further finite difference. No asymptotic extrapolation is assumed.
        diff = (d+1)*u-d*y, (d+1)*v-d*x
        print(f"{d:2}  {show(ratio)}  {show((x, y))}  {show(diff)}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    main()
