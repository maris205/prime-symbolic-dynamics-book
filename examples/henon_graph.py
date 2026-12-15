"""Shared-hole graph and the q=3,5 interaction. Python 3.10+, NumPy.

The positive finite graph uses weights 1/q^2. A separate two-sided experiment
uses unit edges and a common coupling g. The fourth-order walk calculation
is rational. Eigenvalues and Fourier responses are floating-point checks.
Run with assertions enabled.
"""
from dataclasses import dataclass
from fractions import Fraction
from math import fsum, isqrt, pi

import numpy as np


COUPLINGS = (.2, .1, .05, .025)
RADII = (45, 90)
LAYERS = (3, 5)
CENTRE = np.arange(-7, 8)
PHASE = np.exp(-2j*pi*np.arange(15)/15)


def prime(n):
    return n >= 2 and all(n % r for r in range(2, isqrt(n)+1))


def edges(n):
    """All (i,j,q) with 1 <= i < j <= n, j = i+q and q dividing 2*i+1."""
    return [(i, i+q, q)
            for q in range(3, n, 2) if prime(q)
            for i in range((q-1)//2, n-q+1, q)]


@dataclass(frozen=True)
class Finite:
    n: int
    edges: list[tuple[int, int, int]]
    isolated: list[int]
    K: np.ndarray
    W: np.ndarray
    S: np.ndarray
    speeds: np.ndarray

    @property
    def trace_error(self):
        return fsum(1/s-1/j for j, s in enumerate(self.speeds, start=1))


def finite(n):
    """Check the induced graph and the two reciprocal matrices at the origin."""
    if n < 1:
        raise ValueError("n must be positive")
    graph = edges(n)
    adj = [set() for _ in range(n+1)]
    K = np.zeros((n, n))
    for i, j, q in graph:
        assert (2*i+1) % q == (2*j+1) % q == 0 and (i-j) % 2 == 1
        adj[i].add(j)
        adj[j].add(i)
        K[i-1, j-1] = K[j-1, i-1] = 1/(q*q)
    isolated = [i for i in range(1, n+1) if not adj[i]]
    assert isolated == [i for i in range(1, n+1) if 3*i+1 > n and prime(2*i+1)]
    assert len(isolated) == sum(1 for p in range(3, 2*n+2, 2)
                                if 3*p > 2*n+1 and prime(p))
    active = set(range(1, n+1)).difference(isolated)
    if active:
        reached, queue = {1}, [1]
        while queue:
            i = queue.pop()
            for j in adj[i]-reached:
                reached.add(j)
                queue.append(j)
        assert reached == active

    diag = np.arange(1., n+1)
    D = np.diag(diag)
    W = np.diag(1/diag)+K/diag[:, None]/diag[None, :]
    S = np.linalg.solve(W, np.eye(n))
    norm = abs(np.linalg.eigvalsh(K)).max()
    row_max = K.sum(axis=1).max()
    assert norm <= row_max+2e-14 < pi*pi/4-2
    assert np.allclose(S, S.T, rtol=0, atol=1e-11)
    S = (S+S.T)/2
    assert np.allclose(S, D-K+K@np.linalg.solve(D+K, K), rtol=0, atol=1e-11)
    speeds = np.linalg.eigvalsh(S)
    assert speeds[0] > 0
    assert abs(speeds-diag).max() <= norm/(1-norm)+1e-11
    data = Finite(n, graph, isolated, K, W, S, speeds)
    assert abs(data.trace_error) < 1e-11
    return data


def neighbours(i, layers=LAYERS):
    """Two-sided graph with one edge in each direction on every active layer."""
    return tuple(j for q in layers if (2*i+1) % q == 0 for j in (i-q, i+q))


def fourth(i, layers=LAYERS):
    """Length-four closed walks avoiding i at all intermediate steps."""
    adj = neighbours(i, layers)
    # Every edge is paired with its reverse step at the starting vertex.
    # The second-order coefficient is zero, so the normalization term vanishes.
    assert sum((Fraction(1, i-j) for j in adj), Fraction()) == 0
    return sum((Fraction(1, (i-j)*(i-k)*(i-l))
                for j in adj for k in neighbours(j, layers) if k != i
                for l in neighbours(k, layers) if l in adj), Fraction())


C4 = np.array([float(fourth(i)) for i in range(15)])
LEADING = (-2j*pi/225)*np.sum(C4*PHASE)


def shifts(g, radius=RADII[-1], layers=LAYERS):
    """Compute lambda_l-l for -7 <= l <= 7, returned in residue order l mod 15."""
    if radius < 7 or abs(g)*2*len(layers) >= 1:
        raise ValueError("use radius >= 7 and a perturbative coupling")
    coords = np.arange(-radius, radius+1, dtype=float)
    matrix = np.diag(coords)
    pairs = [(i+radius, i+q+radius) for q in layers
             for i in range(-radius, radius+1-q) if (2*i+1) % q == 0]
    a = np.array([i for i, _ in pairs], dtype=int)
    b = np.array([j for _, j in pairs], dtype=int)
    matrix[a, b] = matrix[b, a] = -g
    lam, basis = np.linalg.eigh(matrix)
    delta = np.empty(15)
    for l in CENTRE:
        vec = basis[:, radius+l]
        # Rayleigh quotient of H-l I avoids subtracting two close eigenvalues.
        num = fsum((coords-l)*vec*vec)-2*g*fsum(vec[a]*vec[b])
        shift = num/fsum(vec*vec)
        assert abs(shift-(lam[radius+l]-l)) < 1e-11
        delta[l % 15] = shift
    return delta


def response(delta):
    """B(1/15); subtract the exactly vanishing sum of the 15 unperturbed roots."""
    delta = np.asarray(delta)
    if delta.shape != (15,):
        raise ValueError("expected 15 shifts in residue order")
    return np.mean(PHASE*np.expm1((-2j*pi/15)*delta))


def check():
    print("  N edges isolated   norm(K)     max row      min W       min S    trace error")
    for n in (15, 45, 225):
        f = finite(n)
        print(f"{n:3d} {len(f.edges):4d} {len(f.isolated):6d}"
              f" {np.linalg.norm(f.K, 2):12.8f} {f.K.sum(axis=1).max():11.8f}"
              f" {np.linalg.eigvalsh(f.W)[0]:11.8f} {f.speeds[0]:11.8f}"
              f" {f.trace_error:+.3e}")

    expected = {4: Fraction(1, 24), 10: Fraction(-1, 24),
                2: Fraction(-1, 40), 12: Fraction(1, 40)}
    actual = {i: fourth(i) for i in range(15) if fourth(i)}
    assert expected == actual
    print("Exact nonzero quartic shifts:", actual)
    print(f"B/g^4 limit: {LEADING.real:+.12f} {LEADING.imag:+.12f}i")
    for q in LAYERS:
        assert all(fourth(i, (q,)) == 0 for i in range(15))
        worst = max(abs(shifts(g, r, (q,))).max() for g in COUPLINGS for r in RADII)
        assert worst < 1e-13
        print(f"Layer {q} alone: max |shift| = {worst:.3e}")

    print("g       max|delta/g^4-c4|   Re(B/g^4)     Im(B/g^4)      "
          "|error|   cut delta   cut B/g^4")
    prev = None
    for g in COUPLINGS:
        small, large = [shifts(g, r) for r in RADII]
        spread = abs(large-small).max()
        amp = response(large)/g**4
        cut = abs(amp-response(small)/g**4)
        error = abs(amp-LEADING)
        diff = abs(large/g**4-C4).max()
        assert spread < 1e-12 and cut < 1e-10
        if prev is not None:
            # Halving g leaves an order-g^2 correction to both scaled quantities.
            assert .20 < error/prev[0] < .30 and .20 < diff/prev[1] < .30
        prev = error, diff
        print(f"{g:.3f}    {diff:15.8e}  {amp.real:+.10f}  {amp.imag:+.10f}"
              f"  {error:.3e}  {spread:.3e}   {cut:.3e}")


if __name__ == "__main__":
    check()
