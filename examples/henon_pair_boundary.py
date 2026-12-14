"""Single-defect endpoint correction on the CRT samples of henon_pair_scaling.

Python 3.10+ with NumPy. Run without -O. The uncorrected half-difference X,
the boundary term B and the eight-gap sum Y8 share the very same mask and
phase origin. This is a floating-point comparison, not an interval proof.
"""

from math import prod

import numpy as np

from henon_pair_scaling import (DEPTHS, PAD, ROUNDS, SAMPLES, SEED, crt_mask,
                                gap_sum, geometric, logs, phases, primes, stats)
from henon_sieve_local import log_steps


def raw_defect():
    """f_n(-n), ..., f_n(n) for one + at raw time 0, otherwise all -, c=6."""
    n = ROUNDS
    assert n % 2 == 0 and 2*PAD >= n+2
    # The only surviving group is A=(+,-) and has no surviving neighbour.
    # It therefore keeps c=6 even in the adjacent-pair schedule.
    word = [0]*(2*n+3)
    zero = 2*(n+1)
    base = np.array(log_steps(word, 1, n))
    word[n+1] = 1
    delta = np.array(log_steps(word, 1, n)) - base
    assert not delta[:zero-n].any() and not delta[zero+n+1:].any()
    return delta[zero-n:zero+n+1]


def endpoint(signed, t, f):
    """A(t) = sum_s f(2(t-s)-1)*e_s*b_s/2, with t in padded group coordinates."""
    j = np.arange(-ROUNDS+1, ROUNDS, 2)
    s = t - (j+1)//2
    assert s.min() >= 0 and s.max() < signed.shape[1]
    return .5*np.sum(signed[:, s] * f[1::2], axis=1)


def boundary(bits, e, f):
    signed = bits*e
    return (endpoint(signed, bits.shape[1]-PAD, f)
            - endpoint(signed, PAD, f))


def check_orientation(f):
    """Test both entrance phases for a single survivor at every padded location."""
    for H in (9, 78):
        bits = np.eye(H+2*PAD, dtype=bool)
        for sign in (1, -1):
            e = sign*phases(bits)
            # Positive orientation places + at 2s, negative at 2s+1.
            # Summing their difference over raw steps telescopes to A(R)-A(L).
            x = .5*np.sum(logs(bits, e) - logs(bits, -e), axis=1)
            np.testing.assert_allclose(x, boundary(bits, e, f), rtol=0, atol=2e-12)


def compare(z, f):
    qs = primes(z)
    rho = prod(1-1/q for q in qs)
    H = round(rho**-2)
    bits = crt_mask(qs, H)
    e = phases(bits)
    x = geometric(bits, e)
    b = boundary(bits, e, f)
    corrected = x - b
    y8 = gap_sum(bits[:, PAD:-PAD], e[:, PAD:-PAD])
    # Uncentred second moments, with the factor of two included in the cross term.
    terms = (x*x, corrected*corrected, b*b, 2*corrected*b,
             np.abs(x-y8), np.abs(corrected-y8))
    np.testing.assert_allclose(terms[0], terms[1]+terms[2]+terms[3], rtol=0, atol=2e-14)
    return rho, H, [stats(v) for v in terms]


def main():
    f = raw_defect()
    check_orientation(f)
    c_end = .5*np.sum(f[1::2]**2)
    print(f"seed={SEED}  N={SAMPLES}  rounds={ROUNDS}  pad={PAD}")
    print(f"f(-1)={f[ROUNDS-1]:.12f}  f(1)={f[ROUNDS+1]:.12f}  C_end={c_end:.12f}")
    print("Xc = X - B, B = A(T+H) - A(T). Each second row reports sampling SE.")
    print("    z   H   C_end*rho      E[X^2]      E[Xc^2]     E[B^2]     2E[Xc*B]   E|X-Y8|     E|Xc-Y8|")
    for z in DEPTHS:
        rho, H, results = compare(z, f)
        print(f"{z:5d} {H:3d}  {c_end*rho:10.7f}  " + "  ".join(f"{v:10.7f}" for v, _ in results))
        print(" "*23 + "  ".join(f"{se:10.7f}" for _, se in results))


if __name__ == "__main__":
    main()
