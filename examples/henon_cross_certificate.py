"""§12.116. Rational bounds for transfers from coarse to fine angles."""
from math import prod, comb
from henon_shear_certificate import F, root, K0, A0, interval


def half_power(x, n):
    """x ** (n/2), for a nonnegative rational x and positive odd n."""
    x = F(x)
    assert n > 0 and n % 2 and x >= 0
    return x**(n//2)*root(x.numerator*x.denominator)/x.denominator


def angular(p):
    # Integrate 2 (x1+x2+x3+x4)^(-p/2) over sides 1/2,1/2,1/4,1/4.
    assert p in (1, 3)
    numerator = sum(2*(-1)**(i+j)*comb(2, i)*comb(2, j) *
                    half_power(F(2*i+j, 4), 8-p)
                    for i in range(3) for j in range(3))
    return numerator / prod(F(2*i-p, 2) for i in range(1, 5))


def moment(r, n):
    # E (W+r)^(n/2) where W is a sum of two iid unit uniforms.
    assert r >= 0 and n in (1, 3)
    return sum((-1)**j*comb(2, j)*half_power(r+j, n+4) for j in range(3)) / (
        F(n+2, 2)*F(n+4, 2))


def per_direction(p):
    n = 4-p
    w0, w1, w2 = [moment(r, n) for r in range(3)]
    factor = angular(p) / (64*K0 if p == 3 else -24*A0)
    across = factor*(2*w1-w0-w2)
    same = factor*2*w0*(1-half_power(F(1, 2), n))
    return across, same


def gains(eta):
    return tuple(2*p+eta*(s-p)/2 for p, s in (per_direction(3), per_direction(1)))


P, S = gains(0), gains(1)
OPT = (P[1]-P[0])/(S[0]-P[0]+P[1]-S[1])


def report():
    print("Bounds in units 10^(-12); gains in fractions (not percentages)")
    for label, pair in (("angular", (angular(3), angular(1))),
                        ("independent", (K0, A0)),
                        ("pure P", P), ("all sibling replacements", S),
                        ("eta = 8/9", gains(F(8, 9))),
                        ("opt eta", (OPT,)), ("optimum", gains(OPT)),
                        ("change in K,A (pure P)", (-P[0]*K0, -P[1]*A0))):
        print(label, *(x.bounds() for x in pair))
        assert all(x.hi-x.lo < F(1, 10**25) for x in pair)
    assert 0 < P[0].lo < P[0].hi < P[1].lo
    assert 0 < S[1].lo < S[1].hi < S[0].lo
    assert (S[0]-P[0]).lo > 0 and (S[1]-P[1]).hi < 0
    assert 0 < OPT.lo <= OPT.hi < 1
    x, y = gains(OPT)
    assert (x-y).lo <= 0 <= (x-y).hi
    assert F(5392, 10**6) < x.lo < x.hi < F(5393, 10**6)
    # Upper bound on the count/area variance multipliers.
    assert all(0 < t.lo <= t.hi < 1 for t in (*P, *S))


if __name__ == "__main__":
    report()
