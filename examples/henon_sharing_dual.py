"""§12.96. Rational bounds for the continuous two-gain optimum (Python 3.10+)."""
from fractions import Fraction as Q

from henon_sharing_certificate import CG, CH, power

# Gains are expressed as fractions, not percentage points.
SCALE = 10**13
ORDER = 96
T0 = Q(849, 1000)
WEIGHTS = (Q(8488, 10000), Q(8492, 10000))


def floor(x):
    return (x.lo*SCALE) // 1


def ceiling(x):
    return -floor(-x)


def enclosure(length, gap):
    """Mean gains and range of the concave function on this pair of bins."""
    d = 2*length
    lo, hi = Q(gap-1, d), Q(gap+1, d)

    def moment(k):
        t = Q(2*k+1, 2)
        def primitive(g):
            return power(Q(g, d), k+2)
        return (primitive(gap+1)-2*primitive(gap)+primitive(gap-1))*d**2/((t+1)*(t+2))

    g, h = CG*moment(0), CH*moment(1)
    a, b = CG*T0, -CH*(1-T0)

    def f(x):
        return power(x, 0)*(a - b*x)

    ends = (f(lo), f(hi))
    bottom, top = min(map(floor, ends)), max(map(ceiling, ends))
    # f(x)=a sqrt(x)-b x^(3/2) is concave. At its maximum x=a/(3b).
    peak = a/(3*b)
    if peak.hi >= lo and peak.lo <= hi:
        top = max(top, ceiling((2*a/3)*power(peak.hi, 0)))
    return floor(g), ceiling(g), floor(h), ceiling(h), bottom, top


def summed(table):
    return [[tuple(a+b for a, b in zip(x, y)) for y in table] for x in table]


def bounds(n):
    # A signed contribution is an across-half sum minus a within-half sum.
    table = [(0,)*6] + [enclosure(n, j) for j in range(1, 4*n)]
    two = summed(table)
    tot, high = 0, 0
    t, d = T0.numerator, T0.denominator
    pq = [(z.numerator, z.denominator-z.numerator) for z in WEIGHTS]
    gains = [[0, 0] for _ in pq]
    for i in range(1, 2*n):
        for j in range(n+1, 3*n):
            left, right = max(0, n-i, 2*n-j), min(n, 2*n-i, 3*n-j)
            if left >= right:
                continue
            for k in range(3*n-right+1, 4*n-left):
                weight = min(right, 4*n-k)-max(left, 3*n-k)
                assert weight > 0 and 0 < i < j < k
                within = two[i][k-j]
                for across in (two[j][k-i], two[k][j-i]):
                    tot += weight
                    gl, gu = across[0]-within[1], across[1]-within[0]
                    hl, hu = across[2]-within[3], across[3]-within[2]
                    low, up = across[4]-within[5], across[5]-within[4]
                    ml, mu = (t*gl+(d-t)*hl)//d, -((-t*gu-(d-t)*hu)//d)
                    # Chord majorant for |F| on [low,up]; round up.
                    if low >= 0:
                        cap = mu
                    elif up <= 0:
                        cap = -ml
                    else:
                        m = mu if up+low >= 0 else ml
                        cap = -((2*up*low-(up+low)*m)//(up-low))
                    assert cap >= max(ml, -mu)
                    high += weight*cap
                    for (s, r), pair in zip(pq, gains):
                        if s*(gl+gu)+r*(hl+hu) >= 0:
                            pair[0] += weight*gl
                            pair[1] += weight*hl
                        else:
                            pair[0] -= weight*gu
                            pair[1] -= weight*hu
    assert tot == 2*n**4
    den = tot*SCALE
    (g1, h1), (g2, h2) = gains
    assert g1 < h1 and g2 > h2
    # For every t the maximum of these two affine lower bounds dominates
    # their convex combination with equal endpoints.
    alpha = Q(g2-h2, g2-h2+h1-g1)
    lower = (alpha*g1 + (1-alpha)*g2)/den
    upper = Q(high, den)
    assert 0 < lower <= upper < 1
    return gains, den, high, lower, upper


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to verify the certificate")
    gains, den, high, lower, upper = bounds(ORDER)
    assert Q("0.00732789") < lower <= upper < Q("0.00733214")
    print("L =", ORDER, "denominator =", den)
    print("gain numerators (lower bounds):", gains)
    print("dual numerator (upper bound):", high)
    print("lower =", lower, "upper =", upper)
    print(f"common gain in percent, for display: {100*float(lower):.9f} .. {100*float(upper):.9f}")


if __name__ == "__main__":
    main()
