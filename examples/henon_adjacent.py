"""§11.23. Inverse permutations for adjacent position and angular pairings.

Python 3.10+ and NumPy. The fair experiment uses all M=8 paths and the
complete K=0, nu=1 reference table (row constants included). The origin
experiment uses the actual reserved prime slots with no averaging.
"""
from itertools import product
from math import comb

import numpy as np

from henon_anticorrelation import LEVELS, M, X, omega, primes_after
from henon_deterministic import reference
from henon_sharing import PATHS, children, families, tree


def fresh_slots(D):
    """Indices in position-block-major, then parent-angle order."""
    slots = np.arange(M//2)
    if D == M:
        return slots
    return slots.reshape(-1, 2, D//2)[:, 0, :].ravel()


def expand(D, bits, rule):
    """Copy physical directions to the same parent in the next block."""
    assert rule in ("+", "-")
    if D == M:
        return bits
    first = bits.reshape(-1, D//2)
    return np.stack((first, first ^ (rule == "-")), axis=1).ravel()


def position_paths(rule):
    states = np.zeros((1, M), dtype=np.int64)
    for D in LEVELS:
        fresh = fresh_slots(D)
        choices = [expand(D, np.array(b), rule)
                   for b in product((0, 1), repeat=len(fresh))]
        following = []
        for cells in states:
            pairs = families(cells, D)
            following.extend(children(cells, pairs, D, b) for b in choices)
        states = np.array(following)
        assert len(np.unique(states, axis=0)) == len(states)
        for col in states.T:
            assert np.all(np.bincount(col) == len(states)//D)
    assert states.shape == (PATHS, M)
    return states


def inverse_pairs(rule):
    """Reorder angular paths to align each with its position inverse."""
    pos = position_paths(rule)
    for _, _, _, ang in tree(rule):
        pass
    order = {tuple(row): i for i, row in enumerate(ang)}
    inverse = np.argsort(pos, axis=1)
    match = [order[tuple(row)] for row in inverse]
    assert sorted(match) == list(range(PATHS))
    assert np.array_equal(inverse, ang[match])
    return pos, ang[match]


def origin(rule):
    """Reconstruct all prime slot boundaries through M and retain the last block."""
    last = 0
    for j in range(1, M.bit_length()):
        m = 2**j
        primes = primes_after(max(8*m+1, m**4, last), j*m)
        last = primes[-1]
    raw = np.array([((p*r-1)//2) % 2
                    for p, r in zip(primes[::2], primes[1::2], strict=True)])
    eta = np.array([sum(comb(omega(4*n+e), 2) for e in (-1, 1))
                    for n in range(M, 2*M)])
    cells = np.zeros(M, dtype=np.int64)
    for D, bits in zip(LEVELS, raw.reshape(-1, M//2), strict=True):
        pairs = families(cells, D)
        fresh = fresh_slots(D)
        i, k = pairs[fresh].T
        swaps = expand(D, bits[fresh] ^ (eta[i] < eta[k]), rule)
        cells = children(cells, pairs, D, swaps)
    return cells


def scores(table, paths):
    return sum(table[:, i, col] for i, col in enumerate(paths.T))


def moments(table, paths):
    """Return path scores and 64 times the variance, exactly."""
    values = scores(table, paths)
    numerator = table.sum(axis=(1, 2))
    assert np.array_equal(M*values.sum(axis=1), PATHS*numerator)
    ss = ((M*values - numerator[:, None])**2).sum(axis=1)
    assert np.all(ss % PATHS == 0)
    return values, ss//PATHS


def experiment():
    k, bits = reference(M, np.arange(M, 2*M), X)
    table = (k//M)[:, :, None] + bits
    transposed = table.transpose(0, 2, 1)
    columns = [table.sum(axis=(1, 2))]
    for rule in ("+", "-"):
        pos, ang = inverse_pairs(rule)
        ranks = origin(rule)
        assert np.any(np.all(pos == ranks, axis=1))
        print(f"rho={rule}: {len(pos)} inverse pairs; origin ranks {ranks.tolist()}")
        p, vp = moments(table, pos)
        a, va = moments(table, ang)
        at, vat = moments(transposed, ang)
        pt, vpt = moments(transposed, pos)
        assert np.array_equal(p, at) and np.array_equal(a, pt)
        assert np.array_equal(vp, vat) and np.array_equal(va, vpt)
        diff = vp-va
        assert np.any(diff)
        print(f"  position vs angular, untransposed: "
              f"{(diff<0).sum()} smaller, {(diff==0).sum()} equal, {(diff>0).sum()} larger")
        columns.extend([vp, va])
    print(f"M={M}, X=1..{X[-1]}; A(T^t)=P(T), P(T^t)=A(T) path by path")
    print("X  8*mean  64*var P+ A+ P- A-")
    for i in (22, 31, 63, 82, 127, 255):
        print(X[i], *(col[i] for col in columns))


if __name__ == "__main__":
    experiment()
