"""Sections 10.6–10.7. Endpoint matrices at z=1/2, t0=1000.

The principal block has indices 0,...,N-1. One extra column is retained
only for checking the length-N word count. Integer arithmetic certifies
the endpoint sums and the count identities. NumPy's singular values are
floating-point illustrations, not enclosures. Python 3.10+, NumPy.
"""

from collections import defaultdict
from functools import lru_cache
from math import log

import numpy as np

from driven_language_phase import counts, parameters, row


@lru_cache(maxsize=16)
def endpoint_rows(power, size):
    """Each tuple contains s_{i,1},...,s_{i,N-i}, followed by no padding."""
    if size < 1 or power not in (0, 1, 2):
        raise ValueError("Use a positive size and power 0 (log), 1 or 2.")
    params = parameters(1000, size, power)
    rows = []
    for i in range(size):
        signs, depth = row(params, i, size)
        assert len(signs) == size - i and signs[0] == -1
        assert (signs.index(1) if 1 in signs else None) == depth
        rows.append(tuple(signs))
    return tuple(rows)


def matrices(power, size=256):
    """Return float64 arrays (S,E) for the log (0) or power (1,2) schedule."""
    s = np.eye(size)
    e = np.zeros_like(s)
    weights = np.exp2(-np.arange(1, size, dtype=float))
    for i, signs in enumerate(endpoint_rows(power, size)):
        # Drop the entry in column size. The first retained lag is one.
        sequence = np.asarray(signs[:-1])
        w = weights[:len(sequence)]
        s[i, i+1:] = w * sequence
        e[i, i+1:] = w * (1 + sequence)
    return s, e


def exact_sums(rows):
    """Total entry mass, sum of squares, first weights, and column maxima.

    All entries have the common denominator 2^N. Normalize only when
    returning the values for printing and comparing with the numerical SVD.
    """
    n = len(rows)
    column = defaultdict(list)
    total = squares = first = 0
    for i, signs in enumerate(rows):
        lags = [r for r, sign in enumerate(signs[:-1], 1) if sign == 1]
        if not lags:
            continue
        weights = [1 << (n + 1 - r) for r in lags]
        lead = weights[0]
        mass, sq = sum(weights), sum(w*w for w in weights)
        assert lead <= mass < 2 * lead
        assert 3 * lead**2 <= 3 * sq < 4 * lead**2
        total += mass
        squares += sq
        first += lead
        column[i + lags[0]].append(lead)
    peaks = 0
    for values in column.values():
        peak = max(values)
        assert sum(values) < 2 * peak
        peaks += peak
    assert peaks <= first <= 2 * peaks and first <= total <= 2 * first
    unit = 1 << n
    # E(1/sqrt(2))_{i,i+r}^2 = 2(1+s_{i,r})2^{-r}.
    h = 2 * total
    return total / unit, squares / unit**2, first / unit, peaks / unit, h / unit


def exact_counts(rows, power):
    """Compute b_n from nonnegative losses and check b S(1) = e_0^T."""
    n = len(rows)
    numbers, _ = counts(1000, n, power)
    b = [1]
    for j in range(1, n + 1):
        # 2^j(p_{j-1}-p_j) counts inadmissible one-letter extensions.
        lost = 2 * sum(b[i] for i in range(j) if rows[i][j-i-1] == 1)
        b.append(numbers[j-1] - lost)
        assert 0 <= b[j] <= numbers[j-1]
        assert numbers[j-1] + b[j] == numbers[j]
        assert b[j] + sum(b[i] * rows[i][j-i-1] for i in range(j)) == 0
    assert sum(b) == numbers[n]
    # Include the extra column when recovering p_N, not when taking the SVD.
    return numbers[n], b


def sample(power, size):
    rows = endpoint_rows(power, size)
    total, hs2, first, peaks, h = exact_sums(rows)
    number, b = exact_counts(rows, power)
    s, e = matrices(power, size)
    # The exact first row of S(1/2)^{-1} has entries b_j/2^j.
    inverse_row = np.array([v / (1 << j) for j, v in enumerate(b[:-1])])
    np.testing.assert_allclose(inverse_row @ s, np.eye(1, size)[0], atol=2e-14)
    sigma = np.linalg.svd(s, compute_uv=False)
    j_value = 4 * np.sum(sigma**-2) / size**2
    singular = np.linalg.svd(e, compute_uv=False)
    nuclear = singular.sum()
    np.testing.assert_allclose([e.sum(), singular @ singular], [total, hs2],
                               atol=0, rtol=1e-12)
    assert peaks - 1e-12 <= nuclear <= total + 1e-12
    e_root = np.zeros_like(e)
    weights = np.sqrt(0.5)**np.arange(1, size)
    for i, signs in enumerate(rows):
        e_root[i, i+1:] = (1 + np.asarray(signs[:-1])) * weights[:size-1-i]
    sigma_root = np.linalg.svd(e_root, compute_uv=False)
    np.testing.assert_allclose(sigma_root @ sigma_root, h, atol=0, rtol=1e-12)
    p = number / (1 << size)
    return sigma[-1], nuclear, hs2, total, first, peaks, p, h / 4, -log(p), j_value


def main():
    print("schedule N   sigma_min(S)   nuclear(E)   HS^2(E)   "
          "sum(E)   first_sum   peak_sum   p_N   H_N/4   -log(p_N)   J_N")
    for power, label in enumerate(("log", "p=1", "p=2")):
        for n in (16, 32, 64, 128, 256):
            values = sample(power, n)
            print(label, n, *(f"{v:.11g}" for v in values))


if __name__ == "__main__":
    main()
