"""Certified variance and fourth cumulant sums for the u=1 pair law.

All bounds use integers and fractions. The kernel uses odd-lattice distance d
(ordinary gap 2*d). This evaluates the series, without assuming a limit law
for empirical prime windows. Python 3.10+ and sibling examples.
"""

from fractions import Fraction as F
from math import comb, prod

from henon_gap_kernel import DEN, finite, odd_sieve, tail
from henon_twin_multiplier import display


DEPTH, LAST = 92, 58


def show(name, bounds, digits=24):
    a, b = bounds
    assert 0 <= a <= b
    num = (a.numerator*b.denominator, b.numerator*a.denominator)
    print(name, display(num, a.denominator*b.denominator, digits))


def odd_zeta(s):
    """Enclose (1-2^-s)*zeta(s) using the alternating eta integral.

    Integrate the expansion of 1/(1+x) in powers of (1-x)/2 against
    (-log x)^(s-1)/(s-1)! on [0,1]. Its j-th moment is (j+1)^(-s).
    The pointwise remainder after h terms is at most 2^(-h).
    """
    h = 96
    eta = sum(F((-1)**j*comb(i, j), (2**(i+1))*(j+1)**s)
              for i in range(h) for j in range(i+1))
    factor = F(2**s-1, 2**s-2)
    return factor*eta, factor*(eta+F(1, 2**h))


def twin_constant():
    """Remove the odd zeta factors of orders 2, 3, 4 with powers 1, 2, 3."""
    limit, scale = 10**6, 10**36
    lo = hi = scale
    for i, prime in enumerate(odd_sieve(limit//2)):
        if prime:
            p = 2*i+1
            num = (p-2)*p**21
            den = (p-1)**2*(p**2-1)*(p**3-1)**2*(p**4-1)**3
            lo, hi = lo*num//den, -((-hi*num)//den)
    # At x=1/p the residual multiplier is (1-2x)/H(x), where
    # H=(1-x)^2(1-x^2)(1-x^3)^2(1-x^4)^3 = 1-2x+6x^5+...
    # The coefficient absolute sum is <=256. For x<=1/128 this gives
    # 4x^5 <= H-(1-2x) <= 8x^5, so 0 <= 1-(1-2x)/H <= 16x^5.
    # Summing even over all integers above limit costs <=4/limit^4.
    a, b = F(lo, scale)*(1-F(4, limit**4)), F(hi, scale)
    for s in (2, 3, 4):
        lower, upper = odd_zeta(s)
        a /= upper**(s-1)
        b /= lower**(s-1)
    return a, b


def kernel_rows():
    primes = [2*i+1 for i, p in enumerate(odd_sieve((LAST+1)//2)) if p]
    radius = tail(DEPTH)
    for d in range(1, LAST+1):
        a, b = finite(DEPTH, d)
        lo, hi = F(a, DEN)-radius, F(b, DEN)+radius
        weight = prod(F(p-1, p-2) for p in primes if d % p == 0)
        assert lo <= hi and 1 <= weight <= d
        yield weight, max(0, lo, -hi), max(hi, -lo)


def omitted(power):
    # For d >= m, use K_d[n]=0 at the largest even n <= d-2. Then
    # |K_d| <= T(d-3), for T the decreasing formula (4) extended to odd
    # arguments. The majorant d*T(d-3)^power has ratio at most r below,
    # since T(d-2)/T(d-3) <= (30/59)*(1+1/d) and sigma(d)/C2 <= d.
    m = LAST+1
    r = F(m+1, m)**(power+1)*F(30, 59)**power
    assert r < 1
    return m*tail(m-3)**power/(1-r)


def main():
    c, C = twin_constant()
    show("C2", (c, C))
    rows = list(kernel_rows())
    for power, label in ((2, "V"), (4, "kappa4")):
        terms = [(w*lo**power, w*hi**power) for w, lo, hi in rows]
        rest = omitted(power)
        a = sum(lo for lo, _ in terms)
        b = sum(hi for _, hi in terms)+rest
        assert c*a > 0
        show(label+" omitted / C2", (0, rest), 30 if power == 2 else 56)
        show(label+" / C2", (a, b))
        show(label, (c*a, C*b))
        if power == 2:
            for d, (lo, hi) in enumerate(terms[:3], 1):
                show(f"V share at d={d} (%)", (100*lo/b, 100*hi/a), 18)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    main()
