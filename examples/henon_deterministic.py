"""§11.19. Finite-grid selection and the shifted resonance coefficient.

Run with Python 3.10+ and NumPy. For K=0, nu=1 the cyclic block tests
1..15^4 and the first affine batch tests 1..2^8, both with integer checks.
The separate rotation experiment uses floating-point finite sections.
"""
from fractions import Fraction
from itertools import product
from math import isqrt, lcm

import numpy as np


M = 15
ROWS = np.arange(M, 2*M, dtype=np.int64)
X = np.arange(1, M**4 + 1, dtype=np.int64)


def reference(m=M, rows=ROWS, thresholds=X):
    """Remove the common integer part from G, retaining every angular bit."""
    a = 2*(2*rows-1)*(2*rows)
    b = 4*rows-1
    rad = 16*m*m*np.maximum((thresholds[:, None]*b)**2-a*a, 0)
    roots = np.fromiter(map(isqrt, rad.flat), dtype=np.int64,
                        count=rad.size).reshape(rad.shape)
    k = (roots//a+1)//2
    rank = np.arange(m)
    order = np.where(((k//m) % 2)[:, :, None], m-1-rank, rank)
    bits = order < (k % m)[:, :, None]
    assert np.array_equal(bits.sum(axis=2), k % m)

    # Independent check against both floor functions on the same rational grid.
    # For T=floor(2 M L), floor((L ± beta)/2)=floor((T ± (2r+1))/(4M)).
    t = roots//a
    for r in rank:
        g = (t+2*r+1)//(4*m) + (t-2*r-1)//(4*m) + 1
        assert np.array_equal(g, k//m + bits[:, :, r])
    return k, bits


def scaled_sum(bits, cells, d):
    """M times S minus M times the common integer part, at resolution d."""
    width = M//d
    return d*sum(bits[:, i, h*width:(h+1)*width].sum(axis=1)
                 for i, h in enumerate(cells))


def families(cells, d, q):
    for start in range(0, M, d):
        for h in range(d//q):
            slots = [j for j in range(start, start+d) if cells[j] == h]
            assert len(slots) == q
            slots.sort(key=lambda j: ((ROWS[j]-(q-1)//2) % q, ROWS[j]))
            yield np.array(slots), q*h + (np.arange(q)[:, None] + np.arange(q)) % q


def refine(cells, d, q, shifts):
    children = np.full(M, -1, dtype=int)
    for (slots, choices), shift in zip(families(cells, d, q), shifts, strict=True):
        children[slots] = choices[shift]
    assert np.array_equal(children//q, cells)
    assert np.all(np.sort(children.reshape(-1, d), axis=1) == np.arange(d))
    return children


def increments(bits, cells, d, q):
    """Compute M times each family's centered sum and M^2 V at every X."""
    width = M//d
    deltas = []
    for slots, choices in families(cells, d, q):
        sums = np.array([d*sum(bits[:, j, h*width:(h+1)*width].sum(axis=1)
                               for j, h in zip(slots, choice))
                         for choice in choices])
        assert np.all(sums.sum(axis=0) % q == 0)
        deltas.append(sums - sums.sum(axis=0)//q)
    v = sum(np.ptp(delta, axis=0)**2 for delta in deltas)
    return deltas, v


def measure(deltas, v, shifts):
    diff = sum(delta[s] for delta, s in zip(deltas, shifts, strict=True))
    num, den = diff**2, np.maximum(v, 1)
    assert np.all(diff[v == 0] == 0)
    # The float merely locates a candidate. Every comparison is certified
    # in int64, with each cross product bounded by M^8 for this grid.
    j = np.argmax(num/den)
    assert np.all(num*den[j] <= num[j]*den)
    return Fraction(int(num[j]), int(den[j])), X[j], diff


def select(bits, cells, d, q):
    """Lexicographically first minimax shift, with exact ratio comparisons."""
    deltas, v = increments(bits, cells, d, q)
    best = None
    for shifts in product(range(q), repeat=len(deltas)):
        score, x, diff = measure(deltas, v, shifts)
        if best is None or score < best:
            best, selected, peak, change = score, shifts, x, diff
    children = refine(cells, d, q, selected)
    assert np.array_equal(change, scaled_sum(bits, children, d)
                          - scaled_sum(bits, cells, d//q))
    return children, selected, best, peak


def experiment():
    """Return final midpoint ranks and signed errors in units of 1/M."""
    k, bits = reference()
    chosen = crt = np.zeros(M, dtype=int)
    initial = scaled_sum(bits, chosen, 1)
    expected = {3: ((2, 1, 0, 2, 2), Fraction(3025, 2052), 48203),
                15: ((0, 0, 2), Fraction(121, 75), 172)}
    for d, q in [(3, 3), (15, 5)]:
        chosen, shifts, score, peak = select(bits, chosen, d, q)
        assert (shifts, score, peak) == expected[d]
        print(f"D={d} selected shifts={shifts} score={score} first X={peak}")
        zeros = (0,)*(M//q)
        score, peak, _ = measure(*increments(bits, crt, d, q), zeros)
        print(f"D={d} CRT score={score} first X={peak}")
        crt = refine(crt, d, q, zeros)
    assert np.array_equal(crt, 5*((ROWS-1) % 3) + (ROWS-2) % 5)

    result = {}
    for key, ranks in [("CRT", crt), ("selected", chosen)]:
        err = scaled_sum(bits, ranks, M) - initial
        counts = (k//M).sum(axis=1) + bits[:, np.arange(M), ranks].sum(axis=1)
        assert np.array_equal(err, M*counts - k.sum(axis=1))
        j = np.argmax(abs(err))
        assert (abs(err[j]), X[j]) == {"CRT": (92, 44044), "selected": (91, 23014)}[key]
        print(f"{key} ranks={ranks.tolist()}")
        print(f"  max |S2-S0|={Fraction(int(abs(err[j])), M)} first X={X[j]}"
              f"  rms={np.sqrt(np.mean(err**2))/M:.8f}")
        result[key] = ranks, err
    return result


def first_affine_batch():
    """All four 3-row families together, with a single weighted objective."""
    u, q = 2, 3
    rows, x = np.arange(3, 15), np.arange(1, u**8 + 1)
    k, bits = reference(q, rows, x)
    choices = list(product(range(1, q), range(q)))
    tuples = np.array(list(product(choices, repeat=4)))
    a, shift = np.repeat(tuples, q, axis=1).transpose(2, 0, 1)
    # Each consecutive triple contains the three sorting residues once.
    ranks = (a*((rows-1) % q) + shift) % q
    assert ranks.shape == (6**4, 12)
    assert np.all(np.sort(ranks.reshape(-1, q), axis=1) == np.arange(q))
    sums = bits[:, np.arange(len(rows)), ranks].sum(axis=2)
    diff = q*sums - (k % q).sum(axis=1)[:, None]
    weight = 4 + (32*x)**.25
    scores = abs(diff)/(q*weight[:, None])
    winner = np.argmin(scores.max(axis=0))
    assert tuples[winner].tolist() == [[1, 0], [2, 1], [1, 0], [2, 2]]

    # Certify the peaks and the strict minimum by integer cross products.
    # For every X, lo <= scale * weight < lo+1.
    scale = 10**4
    lo = np.array([4*scale + isqrt(isqrt(32*int(t)*scale**4)) for t in x])
    for i, name, expected in [(0, "CRT", (84, 11)), (winner, "affine", (231, -10))]:
        j = scores[:, i].argmax()
        assert (x[j], diff[j, i]) == expected
        peak = abs(diff[j, i])
        assert np.all((abs(diff[:, i])*(lo[j]+1) < peak*lo) | (x == x[j]))
        print(f"U=2 {name} choices={tuples[i].tolist()} ranks={ranks[i].tolist()}")
        print(f"  score={scores[j, i]:.12f} X={x[j]} diff={diff[j, i]}/{q}")
        if i == winner:
            worse = (abs(diff)*lo[j] > peak*(lo[:, None]+1)).any(axis=0)
            assert np.flatnonzero(~worse).tolist() == [winner]


def shifted_resonance():
    """Approximate F(t_+) in §12.68 (16) using the two-sided speed graph."""
    from henon_mixed import decode, periodic_shifts

    t_plus = 1/15 + (np.sqrt(5) - 1)/40

    def coefficient(holes, pad):
        delta = periodic_shifts(holes, pad)
        p = len(delta)
        odd = 2*np.arange(lcm(p, 15)) + 1
        offset = (delta[odd % p] + delta[(odd+1) % p])/2
        # F(0)=0. Subtract it before summation to limit cancellation.
        phase = np.exp(-2j*np.pi*(odd + .5)/15)
        return np.mean(phase*np.expm1(-2j*np.pi*t_plus*offset))

    previous = None
    for pad in (30, 60):
        values = np.array([coefficient({3: k % 3, 5: k % 5}, pad)
                           for k in range(15)])
        missing = max(abs(coefficient(h, pad)) for h in ({3: 1}, {5: 2}))
        assert [decode(v) for v in values] == list(range(15))
        assert np.min(abs(values)) > 9e-9 and missing < 1e-15
        if previous is not None:
            assert np.max(abs(values-previous)) < 1e-14
        print(f"rotation pad={pad} decoded=15/15 origin={values[7]:.9g}"
              f" min modulus={min(abs(values)):.9g} missing={missing:.3g}")
        previous = values


if __name__ == "__main__":
    experiment()
    first_affine_batch()
    shifted_resonance()
