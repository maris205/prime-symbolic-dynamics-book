"""A certified one-sided zero for exp(i (a sin t - b sin(2t))).

With A_n the coefficient of exp(i n t), both A_1 and A_2 vanish at the
same parameters. The opposite coefficients A_-1 and A_-2 do not vanish.
Python 3.10+, standard library only. Run with --check for the certificate.
All decisions in the certificate use exact integer or rational arithmetic.
"""
from fractions import Fraction as F
from math import factorial, lcm


CENTER = F("1.99"), F("3.07125")
RADIUS = F("0.00001")
FINE = F("1.989999230658135"), F("3.071251385185503")
FINE_RADIUS = F(1, 10**15)
ORDER = 48


def coefficients(a, b):
    """Coefficients -4,...,4 of the degree-48 exponential Taylor sum."""
    q = 2*lcm(a.denominator, b.denominator)
    # P(z)/q is purely imaginary on the circle.
    x, y = int(a*q/2), int(b*q/2)
    p = ((1, x), (-1, -x), (2, -y), (-2, y))
    power = {0: 1}
    total = {n: int(n == 0) for n in range(-4, 5)}
    denominator = 1
    for m in range(1, ORDER+1):
        new = {}
        for j, z in power.items():
            for l, w in p:
                new[j+l] = new.get(j+l, 0) + z*w
        power = new
        # Keep a common denominator q**m * m! for the partial sum.
        denominator *= q*m
        for n in total:
            total[n] = total[n]*q*m + power.get(n, 0)
    return {n: F(v, denominator) for n, v in total.items()}


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def certify(center, r):
    """Certify signs on opposite faces and uniform derivative bounds."""
    a, b = center
    require(0 < r < min(a, b) and a+b+2*r < 6, "invalid box")
    c = coefficients(a, b)
    # Taylor remainder of exp(i x) on the real line, then Fourier averaging.
    err = F(6**(ORDER+1), factorial(ORDER+1))
    require(err < F(3, 10**25), "Taylor remainder")
    # Check consistency with the exact integration-by-parts identity
    # n A_n = a/2 (A_{n-1}+A_{n+1}) - b (A_{n-2}+A_{n+2}).
    for n in range(-2, 3):
        residual = n*c[n] - a*(c[n-1]+c[n+1])/2 + b*(c[n-2]+c[n+2])
        require(abs(residual) <= (abs(n)+a+2*b)*err, "Fourier recurrence")
    for n, bound in ((1, F(7, 10**7)), (2, F(3, 10**7))):
        require(abs(c[n])+err < bound, "small center coefficients")
    for n, bound in ((-1, F(".444")), (-2, F(".143")), (3, F(".454"))):
        # Every first parameter derivative has modulus at most one.
        sign = -1 if n == 3 else 1
        require(sign*c[n]-err-2*r > bound, "surviving mode")

    da = {n: (c[n-1]-c[n+1])/2 for n in (1, 2)}
    db = {n: (c[n+2]-c[n-2])/2 for n in (1, 2)}
    # The error of each coefficient difference divided by two is <= err.
    # Every second parameter derivative is bounded by one under the integral.
    pad = err+2*r
    require(-db[1]-pad > F(".449") and abs(da[1])+pad < F(".017"),
            "dominant b derivative in row one")
    require(da[2]-pad > F(".227") and abs(db[2])+pad < F(".042"),
            "dominant a derivative in row two")
    # A_1 > 0 on b_min and < 0 on b_max. A_2 < 0 on a_min and > 0 on a_max.
    # Solve the first row monotonically for b(a), then the second by IVT.
    # The same dominance bounds applied to the averaged Jacobian on any
    # segment imply injectivity, hence uniqueness on the box.
    require(r*F(".432") > abs(c[1])+err, "A_1 face signs")
    require(r*F(".185") > abs(c[2])+err, "A_2 face signs")
    return c


def main():
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check:
        out = certify(CENTER, RADIUS)
        print("Outer center A_1, A_2:", *(f"{float(out[n]):.11g}" for n in (1, 2)))
        require(all(abs(v-u)+FINE_RADIUS < RADIUS for u, v in zip(CENTER, FINE)),
                "box inclusion")
        certify(FINE, FINE_RADIUS)
        print("Both rational boxes certified. Unique simultaneous zero of A_1,A_2.")
        print("Throughout the outer box: A_-1 > .444, A_-2 > .143, A_3 < -.454.")
    print("Approximate (a,b), radians, phi=pi:", *(f"{float(v):.15f}" for v in FINE))
    print("Fine box: center", *(str(v) for v in FINE), "radius", FINE_RADIUS)


if __name__ == "__main__":
    main()
