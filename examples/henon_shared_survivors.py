"""Check the survival kernel and the oscillatory second moment on small wheels.

Here z is a finite test depth, unrelated to the asymptotic choice Y=T^2.
Python 3.10+, NumPy. Run without -O to keep all checks.
"""
from math import pi, prod, sqrt

import numpy as np

from henon_shared_holes import DEPTHS


def check_wheel(z, length=4096):
    qs = DEPTHS[:DEPTHS.index(z)+1]
    w = prod(qs)
    a = np.arange(w)
    g = np.gcd((2*a+1)*(2*a+3), w) == 1
    alive = prod(q-2 for q in qs)
    assert g.sum() == alive
    # Circular pair correlation, with all shifts counted.
    spec = np.fft.fft(g)
    pairs = np.fft.ifft(abs(spec)**2).real
    counts = np.ones(w, dtype=np.int64)
    for q in qs:
        residue = a % q
        counts *= q-4+2*(residue == 0)+(residue == 1)+(residue == q-1)
    assert np.max(abs(pairs-counts)) < 1e-7
    assert counts.sum() == alive**2

    # X chosen to give L=length. For every t compute g(t+d) by translation.
    p = alive/w
    x = (64*length)**2/p
    d = np.arange(length | 1, 2*length+1, 2)
    phase = (1+x*.5*(1/d+1/(d+1))) % 1
    good = (phase >= 1/6) & (phase <= 5/6)
    waves = np.exp(2j*pi*phase)
    h = np.zeros(w, dtype=np.int64)
    zsum = np.zeros(w, dtype=complex)
    kept = np.zeros_like(h)
    for j, phase_ok, wave in zip(d, good, waves):
        row = np.roll(g, -int(j))
        h += row
        zsum += row*wave
        if phase_ok:
            kept += row
    assert h.sum() == len(d)*alive
    assert h.var() <= len(d)+1e-10
    assert np.all(3*kept >= h-2*zsum.real-1e-7)
    # Parseval with the additive twist +rd/w. Multiple d can share a residue.
    grouped = np.zeros(w, dtype=complex)
    np.add.at(grouped, d % w, waves)
    rhs = (abs(spec*np.fft.ifft(grouped))**2).sum()
    lhs = np.mean(abs(zsum)**2)
    assert abs(lhs-rhs) < 1e-7
    return w, h.mean(), h.var(), lhs, kept.min(), kept.max()


def check_integral(n=100_000):
    # Sum the first n complete periods of Phi(1/t^2) exactly up to rounding.
    # Period m contributes (2/3)(sqrt(m+1)-sqrt(m))^3.
    m = np.arange(n, dtype=float)
    lower = (2/3)*np.sum((np.sqrt(m+1)+np.sqrt(m))**(-3))
    # Each omitted term is between (m+1)^(-3/2)/12 and m^(-3/2)/12.
    a, b = lower+1/(6*sqrt(n+1)), lower+(2+n**-1)/(12*sqrt(n))
    partial = np.sum((m+1)**(-1.5))
    c, d = (partial+2/sqrt(n+1))/pi, (partial+2/sqrt(n))/pi
    assert max(a, c) <= min(b, d)
    assert max(b-a, d-c) < 2e-8
    print(f"Phi integral [{a:.10f}, {b:.10f}]  zeta(3/2)/pi [{c:.10f}, {d:.10f}]")


if __name__ == "__main__":
    print(" z    wheel    mean(H)     var(H)   E|Z|^2   min(G)   max(G)")
    for depth in DEPTHS:
        w, mean, var, moment, low, high = check_wheel(depth)
        print(f"{depth:2} {w:8} {mean:10.4f} {var:10.4f} {moment:9.4f} {low:8} {high:8}")
    check_integral()
