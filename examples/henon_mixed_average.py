"""Sections 11.18, 12.63-64: count over angles, no Monte Carlo required.

Use B=0, epsilon=1, c=4*pi^2*exp(2*gamma), integer speeds (K=0).
Each angular count is a constant plus a Bernoulli variable. The moments
below use its exact angular measure, evaluated in floating point.
"""
from math import log, pi, sqrt

import numpy as np


C = 4*pi*pi*np.exp(2*np.euler_gamma)
NU = sqrt(C)/pi


def segment(v):
    k = np.sqrt(np.abs(v))
    pos = v >= 0
    cv = np.empty_like(k)
    jv = np.empty_like(k)
    cv[pos] = np.cos(k[pos])
    jv[pos] = np.sinc(k[pos]/pi)
    cv[~pos] = np.cosh(k[~pos])
    jv[~pos] = np.sinh(k[~pos])/k[~pos]
    return cv, jv


def count_parts(x, a, b):
    """Dirichlet count plus a two-valued correction (Prop. 12.190)."""
    va, vb = (pi*x/a)**2-C, (pi*x/b)**2-C
    ca, ja = segment(va)
    cb, jb = segment(vb)
    m12 = ca*jb+ja*cb
    disc = ca*cb-(va+vb)*ja*jb/2
    # Do not treat a near-zero denominator as a valid numerical count.
    assert np.all(np.abs(ja) > 1e-13) and np.all(np.abs(jb) > 1e-13)
    assert np.all(abs(m12) > 1e-12*(abs(ca*jb)+abs(ja*cb)))
    nd = np.floor(np.sqrt(np.maximum(va, 0))/pi)
    nd += np.floor(np.sqrt(np.maximum(vb, 0))/pi)
    nd += (ca/ja+cb/jb < 0)
    raw = np.arccos(np.clip(disc, -1, 1))/pi
    prob = np.where(m12 > 0, raw, 1-raw)
    return nd, prob, disc, m12


def stats(x):
    n = np.arange(1, int((x/NU+1)/2)+3, dtype=float)
    a, b = 2*n-1, 2*n
    m = 2*a*b/(a+b)
    nd, p, _, _ = count_parts(x, a, b)
    assert nd[-1]+p[-1] == 0
    mean = (nd+p).sum()
    var = (p*(1-p)).sum()
    length = 2*np.sqrt(np.maximum((x/m)**2-NU**2, 0))
    # Independent control: equal speeds have a known mean and counts.
    nr, pr, dr, mr = count_parts(x, m, m)
    assert np.max(abs(nr+pr-length)) < 2e-8
    for beta in (.25, .57, .9):
        exact = np.floor((length-beta)/2)+np.floor((length+beta)/2)+1
        assert np.array_equal(nr+((dr-np.cos(pi*beta))/mr < 0), exact)
    return mean-x*(log(x)-1), var/x, sqrt(var)


def variance_integral(cells=1_000_000):
    u = (np.arange(cells)+.5)/(cells*2*NU)
    frac = np.sqrt(np.maximum(1/(u*u)-4*NU*NU, 0)) % 1
    return np.mean(frac*(1-frac))/(2*NU)


def check():
    print(f"c = {C:.12f}")
    coarse, fine = variance_integral(500_000), variance_integral()
    print(f"Variance coefficient at two mesh sizes: {coarse:.10f}, {fine:.10f}")
    assert abs(coarse-fine) < 1e-5
    print("X            mean minus main       Var/X           SD")
    for k in range(8, 21, 2):
        x = 2**k
        err, ratio, sd = stats(x)
        print(f"{x:8} {err:+18.9f}      {ratio:.9f}    {sd:10.5f}")
        assert abs(err) < 2*log(x)
    assert abs(ratio-fine) < 1e-4


if __name__ == "__main__":
    check()
