"""Two square-root phase tests. Free spectrum, c=1. Python 3.10+, NumPy.

Direct spectral sums without stationary phase or a fit. Divide by J to make
the constant-row limits simple. This is a floating-point check only.
"""
from math import cos, pi, sin, sqrt

import numpy as np

from henon_origin import amplitudes


def bump(u):
    t = (u-1)*(2-u)
    return np.exp(4-1/np.where(t > 0, t, 1e-6))


def mass(order):
    z, weights = np.polynomial.legendre.leggauss(order)
    u = 1.5+z/2
    return np.sum(weights*bump(u)/u)/2


def speeds(d, v):
    e = d+1
    s = np.column_stack((d*e/(e+v), d*e/(d-v))).ravel()
    assert np.all(np.diff(s) > 0)
    return s


def test(s, r, alpha, j):
    # x=s*r_k < (2*alpha*r)^2 <= 8*r^2. Split the hyperbola at k=2*r.
    upper = 8*r*r
    assert s[-1] > upper

    def terms(x):
        y = np.sqrt(x)
        u = y/r
        return np.sum(bump(u/alpha)*u**(-1.5)*np.exp(-2j*pi*alpha*y))

    total = 0j
    for k in range(1, 2*r, 2):
        radius = np.hypot(k, 1/pi)
        total += terms(radius*s[:np.searchsorted(s, upper/radius)])
    for speed in s[:np.searchsorted(s, upper/(2*r))]:
        k = np.arange(2*r+1, int(upper/speed)+1, 2)
        total += terms(speed*np.hypot(k, 1/pi))

    return 2*sqrt(alpha)*np.exp(-1j*pi/4)*total/(j*r**1.5)


def check():
    radii = (24, 48, 96, 192)
    j = mass(160)
    assert abs(j-mass(128)) < 1e-12
    print(f"J={j:.10f}")
    d = np.arange(1, 8*max(radii)**2+3, 2, dtype=np.int64)
    _, _, origin = amplitudes(d)
    print("      model    R      Im(Z1)/J      Re(Z2)/J        combined")
    for name, v in (("zero", 0.), ("constant", .15), ("origin", origin)):
        s = speeds(d, v)
        for r in radii:
            a = test(s, r, 1., j).imag
            b = test(s, r, sqrt(2), j).real
            print(f"{name:>11} {r:4d} {a:13.7f} {b:13.7f} {1.25*a-b:15.7f}")
        if name != "origin":
            assert abs(a-2*sin(pi*v)) < .02
            assert abs(b+2*cos(2*pi*v)) < .02


if __name__ == "__main__":
    check()
