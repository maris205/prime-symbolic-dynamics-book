"""CRT mixing of adjacent distances in the odd first chaos.

Python 3.10+, NumPy, no -O. The small-wheel checks are exact. The spectral
comparison uses finite prime products and a finite prefix of one simulated
compatible translation. All frequencies are free (B=0, epsilon=c=1).
"""

from dataclasses import dataclass
from fractions import Fraction
from math import isqrt, pi, prod

import numpy as np


SEED = 20261215
BLOCKS = 1688
DIGITS = 6
CUTOFF = 997


def odd_primes(limit):
    mask = np.ones((limit+1)//2, dtype=bool)
    mask[0] = False
    for q in range(3, isqrt(limit)+1, 2):
        if mask[q//2]:
            mask[q*q//2::q] = False
    return 2*np.flatnonzero(mask)+1


def classes(a, b, q):
    """Size of {0,a,b} modulo q, with broadcastable arguments."""
    return 1 + (a % q != 0) + ((b % q != 0) & ((b-a) % q != 0))


def check_small_wheel():
    qs = (3, 5, 7, 11)
    m = prod(qs)
    t = np.arange(m)-m//2
    alive = np.gcd(2*t+1, m) == 1
    for d in range(1, 20, 2):
        e = d+1
        for b in (e, d+e):
            actual = np.sum(alive & np.roll(alive, -d) & np.roll(alive, -b))
            expected = prod(q-classes(d, b, q) for q in qs)
            assert actual == expected
    # Extract centred digits using centred division. All words occur once.
    rest = t.copy()
    shift = np.zeros_like(t)
    width = 1
    words = []
    for q in qs:
        digit = (rest+q//2) % q-q//2
        words.append(digit)
        rest = (rest-digit)//q
        shift += width*digit
        width *= q
        assert np.array_equal(shift, (t+width//2) % width-width//2)
    assert np.all(rest == 0) and len(np.unique(np.stack(words, axis=1), axis=0)) == m


def series(d, z):
    """The sum of the two triple products truncated at odd primes q <= z."""
    q = odd_primes(z)
    a = d[:, None]
    den = (1-1/q)**3
    return sum(np.prod((1-classes(a, b, q)/q)/den, axis=1)
               for b in (a+1, 2*a+1))


@dataclass
class Model:
    beta: np.ndarray
    u: np.ndarray
    v: np.ndarray
    s: np.ndarray
    u_lower: list[Fraction]


def lower_bound(radices, digits):
    """Exact lower bound for U valid for every continuation of this row."""
    a, q = 0, 1
    for radix, digit in zip(radices, digits):
        a = a*int(radix)+int(digit)
        q *= int(radix)
    return Fraction(max(0, 2*abs(a)-1), q)


def sample(blocks=BLOCKS, z=CUTOFF, digits=DIGITS, seed=SEED):
    """Use a single PCG64 stream in prime order before grouping the digits."""
    assert blocks > 0 and z >= 3 and digits > 0
    n = np.arange(1, blocks+1, dtype=np.int64)
    diag = n[:, None]+np.arange(digits)-1
    idx = diag*(diag+1)//2+n[:, None]-1  # zero-based Cantor indices
    assert len(np.unique(idx)) == blocks*digits
    size = int(idx.max()+1)
    limit = max(32, 18*size)
    qs = odd_primes(limit)
    while len(qs) < size:
        limit *= 2
        qs = odd_primes(limit)
    qs = qs[:size]
    rng = np.random.Generator(np.random.PCG64(seed))
    stream = rng.integers(0, qs, dtype=np.int64)-qs//2
    rows = qs[idx]
    denom = rows.cumprod(axis=1, dtype=float)
    u = 2*np.abs((stream[idx]/denom).sum(axis=1))
    # Truncating this expansion introduces an absolute error <= 1/denom[:,-1].
    assert np.all((0 <= u) & (u <= 1))
    d, e = 2*n-1, 2*n
    total = series(d, z)
    beta = total/(4*(1+total))
    assert np.all((0 < beta) & (beta < .25))
    h = beta*u
    v = 2*h/(np.sqrt(1+4*h)+1)
    s = np.column_stack((d*e/(e+v), d*e/(d-v)))
    matrix = np.empty((blocks, 2, 2))
    matrix[:, 0, 0], matrix[:, 1, 1] = e, d
    matrix[:, 0, 1] = matrix[:, 1, 0] = np.sqrt(h)
    matrix /= (d*e)[:, None, None]
    assert np.allclose(np.linalg.eigvalsh(matrix)[:, ::-1], 1/s, rtol=2e-14, atol=0)
    assert np.allclose((1/s).sum(axis=1), 1/d+1/e, rtol=2e-14, atol=0)
    lower = [lower_bound(row, word) for row, word in zip(rows, stream[idx])]
    return Model(beta, u, v, s, lower)


def cluster(P, model):
    """Old and new frequency offsets from 2*pi*P^3, one entry per divisor."""
    assert P > 0 and P % 2 == 1 and P < 2*len(model.v)
    d = np.array([j for j in range(1, P+1, 2) if P % j == 0])
    e = d+1
    k = P**3//d
    v = model.v[(d-1)//2]
    # Rationalize the old gap. Direct subtraction loses the narrowest gaps.
    old = (2*d/pi)/(np.hypot(k, 1/pi)+k)
    new = (e*old-(2*pi*P**3)*v)/(e+v)
    assert np.all((old > 0) & (old < 1/(pi*P)))
    return d, old, new


def lines(T, model):
    """Return sorted old and mixed frequencies up to T, both signs counted."""
    assert 0 < T < 2*pi*(2*len(model.s)+.75)  # lower bound for omitted speeds

    def spectrum(speeds):
        pieces = [2*pi*s*np.hypot(np.arange(1, int(T/(2*pi*s))+1, 2), 1/pi)
                  for s in speeds if 2*pi*s <= T]
        if not pieces:
            return np.array([])
        omega = np.concatenate(pieces)
        return np.repeat(np.sort(omega[omega <= T]), 2)

    return spectrum(np.arange(1, 2*len(model.s)+1)), spectrum(model.s.ravel())


def windows(arr, T):
    """Multiplicity in each half-open unit bin [j,j+1), 0 <= j < T."""
    return np.diff(np.searchsorted(arr, np.arange(T+1), side="left"))


def check():
    check_small_wheel()
    model = sample()
    print(f'blocks={BLOCKS} primes<={CUTOFF} digits={DIGITS} seed={SEED}')
    print('n beta u v s1 s2')
    for i in range(5):
        print(i+1, *(f'{x:.10f}' for x in
                     (model.beta[i], model.u[i], model.v[i], *model.s[i])))
    print('P divisors old_max new_min new_max in_1/P(old,new) min_new_spacing')
    for p in (15, 225, 3375):
        d, old, new = cluster(p, model)
        # For these particular six-digit prefixes every extension has U>1/16.
        # With beta>1/16 this implies v>1/512, so every new offset is negative.
        assert min(model.u_lower[(j-1)//2] for j in d) > Fraction(1, 16)
        hits = tuple(np.count_nonzero((0 <= x) & (x <= 1/p)) for x in (old, new))
        assert hits == (len(d), 0)
        spacing = np.diff(np.sort(new)).min()
        print(p, len(d), f'{old.max():.9g} {new.min():.9g} {new.max():.9g}',
              hits, f'{spacing:.9g}')
    print('T counts(old,new) max_unit_bin(old,new)')
    for T in (1000, 10000):
        old, new = lines(T, model)
        alternate = 2*sum(int(T/(2*pi*np.hypot(k, 1/pi)))
                          for k in range(1, int(T/(2*pi))+1, 2))
        assert alternate == len(old)
        bins = [windows(a, T) for a in (old, new)]
        assert all(b.sum() == len(a) for b, a in zip(bins, (old, new)))
        print(T, (len(old), len(new)), tuple(int(b.max()) for b in bins))


if __name__ == '__main__':
    check()
