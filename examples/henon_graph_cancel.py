"""Section 12.54. Rational certificate for an exact zero of two tests.

All checks use fractions. Decimal output is for presentation only.
Run with Python 3.10+ and assertions enabled.
"""
from fractions import Fraction as F
from math import factorial


PI = F("3.14159265359")
H = (1, 3, 5, 15)
CENTRE = F("9.691116"), F("0.488128")
RADIUS = F("0.0001")
Q = ((F("-3.72"), F("2.15")), (F("-2.56"), F("0.37")))
J0 = ((F(".089"), F("-.520")), (F(".619"), F("-.899")))


def speeds(u, v):
    """Offsets from 15*m, before the compact inverse correction."""
    x, y = F(19, 5), F(12, 5)
    d = {1: -x, 4: x, 10: -y, 13: y, 2: -u, 7: v, 12: u-v}
    return [F(l)+d.get(l, 0) for l in range(1, 16)]


def pi_check():
    def atan(q):
        s = sum(F((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(12))
        return s, s+F(1, 25*q**25)

    a, b = atan(5)
    c, d = atan(239)
    lo, hi = 16*a-4*d, 16*b-4*c
    assert PI-F(1, 10**12) < lo < hi < PI+F(1, 10**12)
    # Taylor polynomial through degree 26 for exp(i*t), with |t| < 4.
    assert F(1, 10**12)+F(4**27, factorial(27)) < F(1, 10**10)


def wave(x):
    """Real and imaginary parts of exp(2*pi*i*x) to 1e-10."""
    t = 2*PI*((x+F(1, 2)) % 1-F(1, 2))
    c, s = F(1), F(0)
    for k in range(26, 0, -1):
        c, s = 1-s*t/k, c*t/k
    return c, s


def values(u, v):
    """B(1/h) and Jacobian columns of -sum_h B(1/h)."""
    z = speeds(u, v)
    jac = [[F(0), F(0)] for _ in range(2)]
    coeff = {}
    for h in H:
        cs = [wave(-a/h) for a in z]
        coeff[h] = tuple(sum(ab)/15 for ab in zip(*cs))
        # d[-exp(-2*pi*i*z/h)]/dz = (2*pi*i/h)*exp(-2*pi*i*z/h)
        for j, (p, q) in enumerate(((12, 2), (7, 12))):
            c1, s1 = cs[p-1]
            c0, s0 = cs[q-1]
            jac[0][j] -= 2*PI*(s1-s0)/(15*h)
            jac[1][j] += 2*PI*(c1-c0)/(15*h)
    return coeff, jac


def check():
    pi_check()
    assert set(i for i in range(1, 16)
               if ((2*i+1) % 3 == 0) != ((2*i+1) % 5 == 0)) == {1, 2, 4, 10, 12, 13}
    assert all((2*d+1) % q == 0 for d, q in ((1, 3), (10, 3), (2, 5), (7, 5)))
    coeff, jac = values(*CENTRE)
    # The 1e-8 allowance dominates errors in the sum, in each derivative,
    # and in the individual B coefficients, by the triangle inequality.
    err = F(1, 10**8)
    assert 4*F(1, 10**10) < err
    assert F(16, 15)*(F(4, 10**10)+F(1, 10**12)) < err
    res = [-sum(x) for x in zip(*coeff.values())]
    assert max(map(abs, res))+err < F(1, 10**6)
    assert max(abs(jac[i][j]-J0[i][j]) for i in range(2)
               for j in range(2))+err < F(1, 1000)
    assert coeff[15][0]+err < F("-0.296")
    assert F(8, 15)*F(22, 7)**2*sum(F(1, h*h) for h in H) < 7
    assert Q[0][0]*Q[1][1] != Q[0][1]*Q[1][0]
    assert max(sum(map(abs, row)) for row in Q) < 6
    defect = max(sum(abs(int(i == j)-sum(Q[i][k]*J0[k][j] for k in range(2)))
                     for j in range(2)) for i in range(2))
    assert defect < F(".003")
    assert defect+6*(F(".002")+28*RADIUS) < F(".04")
    assert 6*F(".000001")+F(".04")*RADIUS < RADIUS
    # Section 12.54 (10). The Taylor lower bound gives log(10) < 7/3.
    assert sum(F(7, 3)**j/factorial(j) for j in range(8)) > 10
    assert 4*F(22, 7)**2*16**2 < 11000
    change = F(22, 7)*F(1, 10**7)*F(73, 3)+F(11000, 10**10)
    assert change < F(9, 10**6)
    image = 6*F(".000001")+F(".04")*RADIUS
    assert image+6*change < RADIUS
    assert F(".296")-RADIUS-change > F(".29")
    print("All rational bounds for contraction and continuation passed.")
    for h, (a, b) in coeff.items():
        print(f"h={h:2}  B(1/h) at centre = {float(a):+.9f} {float(b):+.9f}i")
    print("A(1) at centre =", *(f"{float(t):+.10f}" for t in res))
    print("Jacobian =", [[round(float(t), 7) for t in row] for row in jac])


if __name__ == "__main__":
    check()
