"""Finite same-hole experiment. NumPy proposes eigenvectors of W on [1,196].
Integer residual bounds certify every eigenvalue interval and count threshold.
Only decimal formatting and the search for trial eigenvectors use floating point.
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from math import isqrt

import numpy as np
from henon_grouped import SHIFTED, rank

N = 196
STATES = 19*23
BASE = 1 << 27
S = BASE**2
UNIT = 10**9
CENTERS = (151499598287, 152751967775)  # Divide by UNIT.
HALF = 5
WALSH = np.array([[1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]], dtype=np.int64)
ETA = 1-2*(np.arange(STATES, dtype=np.int64) % 2)
ETA[-1] = 0
DEN = STATES*4*64
assert ETA.sum() == 0


def eigbox(z, refine=None):
    """Enclose all eigenvalues of W_z, largest first, in units 1/S."""
    i = np.arange(1, N+1, dtype=np.int64)
    W = np.diag(1/i)
    edges = []
    for p in (3, 5, 19, 23):
        a = i[:-p][(i[:-p]-7-15*z) % p == 0]
        b = a+p
        d = (p*p*a*b)[:, None]
        W[a-1, b-1] = W[b-1, a-1] = 1/d[:, 0]
        edges.append((a-1, b-1, d))
    w, X = np.linalg.eigh(W)
    L = np.rint(w[::-1]*S).astype(np.int64)
    V = np.clip(np.rint(X[:, ::-1]*S), -S, S).astype(np.int64)
    assert np.max(np.abs(V)) <= S and 0 < L[-1] <= L[0] < 2*S
    assert np.all(np.max(np.abs(V), axis=0) >= S//2)
    # W V has one diagonal and at most eight edge terms per entry.
    # All floor divisions are integer operations, including on negative entries.
    A = V//i[:, None]
    for a, b, d in edges:
        A[a] += V[b]//d
        A[b] += V[a]//d
    # Split into base-2^27 digits to evaluate L*V/S within two units.
    # All products and sums fit in int64 (intermediate magnitudes < 16*S).
    vh, vl = divmod(V, BASE)
    lh, ll = divmod(L, BASE)
    approx = vh*lh+(vh*ll+vl*lh)//BASE
    # Spectral distance <= residual norm / vector norm; sqrt(N) = 14.
    E = 28*(np.max(np.abs(A-approx), axis=0)+11)
    assert np.all(L[:-1]-E[:-1] > L[1:]+E[1:]) and L[-1] > E[-1]
    if refine is not None:
        return refine(L, E, V, edges)
    return L-E, L+E


def speed_boxes(refine=None):
    """Enclose pairs d so that harmonic speed m=2*S/d."""
    raw = np.stack([eigbox(z, refine) for z in range(STATES)])
    return raw[:, :, ::2]+raw[:, :, 1::2]


def threshold(M, x, d):
    """Exact reference cutoff for X=x/UNIT and m=2*S/d, nu=1."""
    b = 2*S*UNIT
    rad = 16*M*M*max(0, (int(x)*int(d))**2-b*b)
    return (isqrt(rad)//b+1)//2


def cutoffs(boxes, center, half=HALF):
    """Rational endpoints bracket the same count for every row in each state."""
    out = np.empty((STATES, N//2), dtype=np.int64)
    for n in range(1, N//2+1):
        M = 1 << (n.bit_length()-1)
        low, high = boxes[:, :, n-1].T
        a = threshold(M, center-half, low.min())
        b = threshold(M, center+half, high.max())
        if a == b:
            out[:, n-1] = a
        else:
            for z in range(STATES):
                a = threshold(M, center-half, low[z])
                b = threshold(M, center+half, high[z])
                assert a == b
                out[z, n-1] = a
    return out


def projected(k):
    """Numerators over DEN for independent B and the same-source correction."""
    weighted = np.zeros((STATES, 4), dtype=np.int64)
    for n, ks in enumerate(k.T, 1):
        m = n.bit_length()-1
        M = 1 << m
        width = max(M//4, 1)
        # All later words are uniform. The four first words index four cells
        # (or repeated singleton ranks when M < 4).
        positions = rank(m, np.arange(4)*(1 << (m+m%2))//4, n-M, SHIFTED)//width
        whole, extra = divmod(ks[:, None], M)
        start = width*np.where(whole % 2 == 0, positions, M//width-1-positions)
        weighted += whole*64+np.clip(extra-start, 0, width)*(64//width)
    independent = weighted.sum(axis=0) @ WALSH.T
    delta = ((ETA @ weighted)*WALSH[0]) @ WALSH.T
    return independent, delta


def energy_changes(b, d):
    """Energy changes before and after subtracting each z's uniform word mean."""
    # The per-z constant term only pairs with character zero (the U1 sign).
    terms = (2*b+d)*d
    return int(terms.sum()), int(terms[1:].sum())


def experiment():
    """List (center, independent, delta) for the two certified height intervals."""
    boxes = speed_boxes()
    results = []
    for x, pos in zip(CENTERS, (0, 16), strict=True):
        k = cutoffs(boxes, x)
        assert np.array_equal(np.flatnonzero(np.ptp(k, axis=0))+1, [76])
        active = k[:, 75] == pos+1
        assert np.all(k[:, 75] == pos+active) and active.sum() == 391
        assert ETA @ active == -2
        base, delta = projected(k)
        assert tuple(delta) == (-8, -8 if pos == 0 else 8, 8)
        change, mixed = energy_changes(base, delta)
        assert mixed == (4189440 if pos == 0 else -3965440)
        assert (change > 0 if pos == 0 else change < 0)
        results.append((x, base, delta))
    return results


if __name__ == "__main__":
    for x, b, d in experiment():
        print("center, half-width (units 1e-9)", x, HALF)
        print("B independent, delta (denominator)", b, d, DEN)
        print("cross term, delta squared, net (denominator)",
              2*b@d, d@d, (2*b+d)@d, DEN**2)
        print("relative change", float((2*b+d)@d)/float(b@b))
        print("net after per-z centering (denominator)", energy_changes(b, d)[1], DEN**2)
