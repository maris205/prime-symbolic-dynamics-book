"""§12.120. Interval bounds on infinite delay sums. Standard library only."""
from functools import cache
from math import comb, prod
from henon_shear_certificate import Interval, F, K0, A0, root
from henon_cross_certificate import half_power, moment


@cache
def angular(p, q):
    """Integral of I_q(t)t^(-p/2) from the four interval factors."""
    assert p in (1, 3) and q >= 2
    numerator = q*sum((-1)**(i+j)*comb(2, i)*comb(2, j) *
                      half_power(F(i, 2)+F(j+2, 2*q), 8-p)
                      for i in range(3) for j in range(3))
    return numerator/prod(F(2*i-p, 2) for i in range(1, 5))


def spatial(q, n, shifted):
    """Signed sum of distances to power n/2, including the 1/q average."""
    return (2*moment(2*q-2 if shifted else 0, n) -
            moment(q-2, n)-moment((3*q-2) if shifted else q, n))/q


@cache
def gains(k, shifted):
    """Relative reductions. A negative entry indicates an increase."""
    q = 1 << k
    sign = -1 if shifted else 1
    j3, j1 = (angular(p, q) for p in (3, 1))
    c1, c3 = (spatial(q, n, shifted) for n in (1, 3))
    assert 0 < j3.lo <= j3.hi < F(1, 2*q)
    assert 0 < j1.lo <= j1.hi < F(1, 8*q)
    assert (sign*c1).hi < 0 and c3.hi < 0
    return -sign*j3*c1/(16*q*K0), sign*j1*c3/(6*q*A0)


def total(shifted, terms=32):
    """Absolute tail in each normalized coefficient ≤ sum of 8 q^(-b/2)."""
    out = []
    for i, b in enumerate((5, 3)):
        partial = sum(gains(k, shifted)[i] for k in range(1, terms+1))
        tail = 8*half_power(F(1, 2**(terms+1)), b)/(1-half_power(F(1, 2), b))
        out.append(Interval(partial.lo-tail.hi, partial.hi+tail.hi))
    return tuple(out)


def report():
    print("Relative variance reductions in units of 10^(-12), not percent")
    for shifted in (False, True):
        print("previous block, opposite" if shifted else "same block, same")
        for k in range(1, 9):
            print(k, *(x.bounds() for x in gains(k, shifted)))
        x, y = total(shifted)
        print("infinite", x.bounds(), y.bounds())
        assert all(v.hi-v.lo < F(1, 10**12) for v in (x, y))
        if shifted:
            assert F(15, 10000) < x.lo < x.hi < F(16, 10000)
            assert F(49, 1000) < y.lo < y.hi < F(50, 1000)
        else:
            assert F(70, 10000) < x.lo < x.hi < F(71, 10000)
            assert -F(133, 1000) < y.lo < y.hi < -F(132, 1000)
    print("First angular moments J3, J1", *(angular(p, 2).bounds() for p in (3, 1)))


if __name__ == "__main__":
    report()
