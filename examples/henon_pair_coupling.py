"""Two sieve depths, one CRT shift per row. Python 3.10+ and NumPy.

The old wheel is read at the reduction of the new origin. Neither global
phase at that origin is reconstructed. A two-time product of relative phases
and squares of corrected readings are invariant under both unknown signs.
All reported finite-sample standard errors use independent paired rows.
"""

from math import exp, log, prod, sqrt

import numpy as np

from henon_pair_boundary import boundary, raw_defect
from henon_pair_scaling import PAD, ROUNDS, SEED, geometric, phases, primes, stats


CASES = ((199, 1990), (1999, 19990), (43, 43**2))
N = 8192


def coupled_masks(qs, z, v, H):
    """Use the same forbidden classes up through z, including both buffers."""
    rng = np.random.Generator(np.random.PCG64([SEED, z, v]))
    rows = np.arange(N)
    width = H + 2*PAD
    # Last column catches all hits past the sampled word.
    mask = np.ones((N, width+1), dtype=bool)
    for q in qs:
        bad = rng.integers(q, size=N, dtype=np.int64)
        for offset in range(0, width, q):
            mask[rows, np.minimum(offset+bad, width)] = False
        if q == z:
            old = mask[:, :width].copy()
    new = mask[:, :width]
    assert not (new & ~old).any()
    return old, new


def conditional_parity(count, fresh, H):
    """Exact finite transition law, evaluated in floats. No Poisson assumption.

    For q>H each of s old survivors occupies a distinct residue. With
    probability s/q exactly one is deleted and the relative sign flips.
    Work backwards over the new primes to integrate out the fresh classes.
    """
    assert fresh[0] > H
    s = np.arange(H+1)
    f = np.ones(H+1)
    for q in reversed(fresh):
        hit = s[1:]/q
        f[1:] = (1-hit)*f[1:] - hit*f[:-1]
    return f[count]


def covariance(a, b):
    """Unbiased sample covariance and its paired delete-one jackknife SE."""
    n = len(a)
    scores = (a-a.mean())*(b-b.mean())
    cov = scores.sum()/(n-1)
    leave_one = ((n-1)*cov - n*scores/(n-1))/(n-2)
    se = sqrt((n-1)/n * np.sum((leave_one-cov)**2))
    return cov, se


def check(z, v, f):
    qs = primes(v)
    base, fresh = [q for q in qs if q <= z], [q for q in qs if q > z]
    assert base[-1] == z and fresh
    rho, rho_new = (prod(1-1/q for q in ps) for ps in (base, qs))
    H = round(rho**-2)
    old, new = coupled_masks(qs, z, v, H)
    e0, e1 = phases(old), phases(new)
    relative = e0*e1
    core = slice(PAD, PAD+H)
    deleted = (old[:, core] & ~new[:, core]).sum(axis=1)
    signs = relative[:, PAD]*relative[:, PAD+H]
    np.testing.assert_array_equal(signs, 1-2*(deleted % 2))
    expected = H*(rho-rho_new)
    mean, se = stats(deleted)
    assert abs(mean-expected) < 6*se
    cond = conditional_parity(old[:, core].sum(axis=1), fresh, H)
    gap, gap_se = stats(signs-cond)
    assert abs(gap) < 6*gap_se

    # Separate phase choices change neither of these squared observables.
    a, b = ((geometric(mask, e)-boundary(mask, e, f))**2
            for mask, e in ((old, e0), (new, e1)))
    print(f"{z} -> {v}  H={H}  H*rho_old^2={H*rho**2:.6f}  H*rho_new^2={H*rho_new**2:.6f}")
    print(f"  deletions    {mean:.7f} ({se:.7f})  exact mean {expected:.7f}")
    print("  phase product %.7f (%.7f)  conditional mean %.7f (%.7f)"
          % (*stats(signs), *stats(cond)))
    print(f"  E[Xc^2] old {a.mean():.7f} new {b.mean():.7f}")
    print("  Cov(Xc_old^2, Xc_new^2) %.8f (%.8f)" % covariance(a, b))


def main():
    print(f"paired N={N}  PCG64([{SEED},z,v])  rounds={ROUNDS}  pad={PAD}  (SE)")
    f = raw_defect()
    for z, v in CASES:
        check(z, v, f)
    print(f"Fixed ratio 10, tau=1: limiting phase product {exp(-exp(np.euler_gamma)*log(10)):.7f}")


if __name__ == "__main__":
    main()
