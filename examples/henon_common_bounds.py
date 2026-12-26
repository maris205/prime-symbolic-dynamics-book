"""Rational checks for the height projections in §§12.155–12.159.

All constants used by the proof are upper or lower bounds, independent of
the test at 196 vertices.  Run with ordinary assertions enabled.
"""
from fractions import Fraction as Q


def budget():
    a = Q(49, 100)
    lo, hi = 28, 32
    delta = Q(324, 10**6)
    cut = 2048
    eta = (0, 1, 2, Q(2415, 1000), 0, Q(2415, 1000), 2, 1)
    assert (eta[3]-1)**2 > 2
    assert 2*a*hi < hi
    # Fourier transform of the smoothed triangular height weight.
    pi_min, pi_max = Q(314, 100), Q(22, 7)
    assert 3*pi_max < 10
    assert ((3+Q(2,100))*pi_max/(pi_min*a)**2
            + 2/(pi_min*a)+2/(pi_min*a)**2) < 10
    low = Q(0)
    for h in range(1, hi):
        y = h/(2*a*lo)
        cost = (int(h > 1)+y*y/3 if h % 4 == 1
                else (2 if h % 4 == 2 else 1)*y*y)
        low += eta[h % 8]*cost/h**2
    mid = sum(eta[h % 8]/(2*a*lo*h) for h in range(hi, cut+1))
    high = 2*40*eta[3]/cut
    assert low < Q(204,1000) and mid < Q(206,1000) and high < Q(95,1000)

    # Bound zeta(2) without a precise value of pi, and log(2) by atanh.
    zeta2 = Q(1645,1000)
    assert sum(Q(1,k*k) for k in range(1,101))+Q(1,100) < zeta2
    log2 = Q(694,1000)
    assert 2*(sum(Q(1, (2*k+1)*3**(2*k+1)) for k in range(4))
              +Q(1,9*3**9)*Q(9,8)) < log2
    intercept = hi*(1+delta)*zeta2+4
    slope = 2*log2
    # Even depths from 6 onward, with ratio 2^-8.
    q = Q(1,256)
    mass = delta+Q(2,2**20)/(1-q)
    first = 4*delta+Q(2,2**20)*(6/(1-q)+2*q/(1-q)**2)
    perturb = 10*(mass*intercept+first*slope)
    assert perturb < Q(203,1000)
    assert 1-low-mid-high-perturb > Q(294,1000)
    assert 1-Q(204+206+95+203,1000) == Q(292,1000)
    assert 2/pi_max**2*Q(292,1000) > Q(55,1000)
    # Grid spacing at least 2*lo; row density > 0.006.
    assert 1+2*zeta2/(2*lo*pi_min*a)**2 < Q(1001,1000)
    assert Q(1889,10000)**2*lo < 1 and Q(1768,10000)**2*hi > 1
    density = (Q(1889,10000)-Q(1768,10000))/2
    assert density > Q(6,1000)
    lower = a*Q(6,1000)*Q(55,1000)**2/Q(1001,1000)
    assert lower > Q(8,10**6)
    return (low, mid, high, perturb), lower


if __name__ == "__main__":
    losses, lower = budget()
    for name, val in zip(("low", "mid", "high", "speed"), losses, strict=True):
        print(name, float(val))
    print("retained (lower bound)", float(1-sum(losses)))
    print("window constant (lower bound)", lower, float(lower))
