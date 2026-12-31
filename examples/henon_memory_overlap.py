"""Shared, possibly composite, sieve modulus in two consecutive levels.

The left mask is 1_{3|s} on canonical representatives modulo b. At
right shift h use left[inv2*(s-h) mod b]. Compare the two complementary
classes, with angular orders k and 2k and spatial frequencies 2j/b and
j/b. The grids contribute a relative -j/(2b) phase in turns.

first and full are signed spatial overlap sums. The gains are normalized
variance *reductions* (positive means smaller) at nu=1, including the
one-half probability of selecting the pair. Finite b gives a frozen
spectral sum with zero limiting width correction, not a sample of the
entire varying-modulus lattice at finite height.

Python >=3.10, NumPy. No external zeta implementation is required.
"""
from math import comb, gcd, pi, sqrt

import numpy as np


# Small contiguous prime products for finite FFT tests. In the limit
# the least prime in the shared modulus must also tend to infinity.
DEFAULT = (5, 7, 5*7, 7*11, 5*7*11, 7*11*13, 5*7*11*13,
           7*11*13*17, 5*7*11*13*17, 7*11*13*17*19)
SHIFTS = (0, 3)
STAR = sqrt(.5)/pi**2*(2/3)*(2**1.5-1)


def _eta(x, order=56):
    """Sum (-1)^n/(x+n)^(3/2), n>=0, via Euler's alternating transform.

    For x>0 each forward difference with signs +,-,+,... is between
    0 and x^(-3/2), by the positive exponential integral representation.
    The order-term truncation error is at most 2^(-order)*x^(-3/2)
    in exact arithmetic.
    """
    out = np.zeros_like(x, dtype=float)
    for j in range(order):
        weight = sum(comb(n, j)*2.**(-n-1) for n in range(j, order))
        out += (-1)**j*weight*(x+j)**(-1.5)
    return out


Z = float(_eta(1.))/(1-2**(-.5))
SCALE = STAR*Z*2**(-2.5)


def _sums(x, g, integer_weight, order):
    """x ranges over (0,1]; extend each atom by every nonnegative integer."""
    tail = _eta(x, order)
    out = {}
    for h in SHIFTS:
        overlap = g*np.cos(2*pi*(h-.5)*x)
        terms = overlap*tail
        out[h] = dict(first=float(np.sum(overlap*x**(-1.5))),
                      full=float(terms.sum()),
                      integer=float(-SCALE*np.sum(terms*integer_weight)),
                      fractional=float(-SCALE*np.sum(terms*(1-integer_weight))),
                      gain=float(-SCALE*terms.sum()),
                      dc=float(-SCALE*terms[-1]))
    return out


def _row(b, order, verify):
    assert b >= 5 and gcd(b, 6) == 1
    s = np.arange(b, dtype=np.int64)
    j = s+1
    x = j/b
    left = (s % 3 == 0)
    # Normalized DFT of the left indicator at 2j. The second class
    # contributes its complement. Both powers include the DC bin j=b.
    freq = 2*j % b
    folded = np.fft.rfft(left)[np.minimum(freq, b-freq)]/b
    upper = freq > b//2
    folded[upper] = folded[upper].conj()
    g = abs(folded)**2+abs((freq == 0).astype(float)-folded)**2
    # For fixed j the integer-frequency k are multiples of b/gcd(b,j)
    # since b is odd. Their fraction in the zeta weight is exact.
    fraction = (np.gcd(j, b)/b)**1.5
    row = _sums(x, g, fraction, order)
    if verify:
        assert abs(g.sum()-1) < 2.e-14
        assert abs(g[-1]-(left.mean()**2+(1-left.mean())**2)) < 2.e-14
        for h in SHIFTS:
            right = left[((b+1)//2*(s-h)) % b]
            assert right.sum() == left.sum()
            # Before the shift the mask has just two residues modulo six.
            v = (s-h) % b
            np.testing.assert_array_equal(right, (v % 6 == 0) | ((v+b) % 6 == 0))
            right_hat = np.fft.fft(right)[j % b]/b
            np.testing.assert_allclose(right_hat, np.exp(-2j*pi*h*x)*folded,
                                       atol=4.e-15, rtol=0)
            dc = (j == b).astype(float)
            mixed = folded*right_hat.conj()+(dc-folded)*(dc-right_hat.conj())
            direct = np.sum((np.exp(-1j*pi*x)*mixed).real*x**(-1.5))
            assert abs(direct-row[h]["first"]) < 1.e-11
            assert abs(row[h]["integer"]+row[h]["fractional"]-row[h]["gain"]) < 1.e-14
    return row


def windows(moduli=DEFAULT, order=56, verify=False):
    """Rows keyed by b and shift h=0,3. dc counts only j divisible by b."""
    return {b: _row(b, order, verify) for b in moduli}


def constants(order=56):
    """Atomic limit, with h=0 for the control and h=3 for the shifted mask."""
    # Two classes with equal nonzero-mode power; the DC mass is 5/9.
    g = np.array([1/6, 1/18, 0., 1/18, 1/6, 5/9])
    return _sums(np.arange(1, 7)/6, g, np.array([0., 0., 0., 0., 0., 1.]), order)


def _hurwitz(x, n=96):
    """Independent Euler-Maclaurin check for zeta(3/2,x)."""
    y = x+n
    tail = 2*y**(-.5)+.5*y**(-1.5)+.125*y**(-2.5)-(7/384)*y**(-4.5)
    return np.sum((x[..., None]+np.arange(n))**(-1.5), axis=-1)+tail


def baselines():
    """Single-block-per-level diagonal constants for the two mask shapes."""
    left = np.array([2/9, 2/9, 5/9])
    right = np.array([1/6, 1/18, 0., 1/18, 1/6, 5/9])
    return tuple(float(STAR*Z/2*(g @ _hurwitz(np.arange(1, len(g)+1)/len(g))))
                 for g in (left, right))


def check_chain(b, d):
    """Check the selected band before width correction and the last projection."""
    assert d > 0 and d % 2 and gcd(b, 6) == 1
    scale = 1 << d
    j = (b + 4*scale-1)//(4*scale)
    while gcd(j, b) != 1:
        j += 1
    assert 3*scale*j <= b
    delta = scale*j/b
    phase_sum = 0j
    count = (b+2)//3
    amplitude = np.sin(pi*count/b)/(b*np.sin(pi/b))
    if b < 100000:
        n = np.arange(b)
        base = np.fft.fft(3*n < b)[1]/b
        assert abs(abs(base)-amplitude) < 1.e-14
    for i in range(d+1):
        mult = 1 << (d-i)
        ji = mult*j
        assert (1 << i)*ji == scale*j
        assert (1 << i)*mult == scale
        nearest = (i*b-ji+1)//2
        shift = nearest*pow(ji, -1, b) % b
        error = (2*shift*ji + ji - i*b + b) % (2*b) - b
        assert abs(error) <= 1
        phase = (-1)**i*np.exp(-1j*pi*error/b)
        phase_sum += phase
        if b < 100000:
            mask = 3*((ji*(n-shift)) % b) < b
            observed = np.fft.fft(mask)[ji]/b * np.exp(-1j*pi*ji/b)
            assert abs(observed-base*phase) < 2.e-14
    assert abs(phase_sum) <= pi*(d+1)/b + 2.e-14
    last = STAR*(j/b)**(-1.5)*amplitude**2
    assert abs(last/(STAR*delta**(-1.5)*amplitude**2) /
               scale**1.5 - 1) < 1.e-14
    print("Chain d, b, phase residual, last band:", d, b, abs(phase_sum), last)


def check(rows):
    fine = windows(rows.keys(), order=72, verify=True)
    err = max(abs(row[h][k]-fine[b][h][k])
              for b, row in rows.items() for h in SHIFTS for k in row[h])
    assert err < 1.e-12
    result = constants()
    x = np.arange(1, 7)/6
    # Group the first and second half of each period of the sign.
    alt = 2**(-1.5)*(_hurwitz(x/2)-_hurwitz((x+1)/2))
    np.testing.assert_allclose(alt, _eta(x), atol=2.e-14, rtol=0)
    assert abs(float(_hurwitz(np.array(1.)))-Z) < 1.e-14
    for h, sign in ((0, 1), (3, -1)):
        g = sign*sqrt(3)/12*(alt[0]-alt[4])+(alt[1]-alt[3])/36
        assert abs(result[h]["fractional"]+SCALE*g) < 1.e-14
        assert abs(result[h]["integer"]-SCALE*(5/9)*Z*(1-2**(-.5))) < 1.e-14
    assert result[3]["fractional"] > 0 > result[0]["fractional"]
    print("Max change after extending the Euler sum from 56 to 72 terms:", err)


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    rows = windows()
    print("b h", *constants()[0].keys())
    for b, data in list(rows.items())+[("limit", constants())]:
        for h, row in data.items():
            print(b, h, *row.values())
    left, right = baselines()
    print("Diagonal left, right:", left, right)
    print("Mean relative gain at alpha=1/7, equally weighted sides:",
          constants()[3]["gain"]/(7/6*(left+right)/2))
    if args.check:
        check(rows)
        from math import prod
        primes = (7, 11, 13, 17, 19, 23, 29, 31)
        for d in (1, 3, 5, 7):
            check_chain(prod(primes[:d+1]), d)
