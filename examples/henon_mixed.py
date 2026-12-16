"""Sections 11.18 and 12.58-62. Mixed boundary and joint residues.

Python 3.10+, NumPy. Use assertions. The first experiment compares transfer
roots to conforming linear elements. The second uses finite sections of the
two-sided speed operator, not finite samples of the high-frequency limit.
"""
from math import cos, cosh, lcm, pi, sin, sinh, sqrt, tan, prod

import numpy as np

from henon_graph import finite


THETA = pi/4
C = 1.
GROUPS = (3, 4, 6, 8, 12, 16, 24, 32, 48, 64)
ROOTS = np.exp((-2j*pi/15)*np.arange(15))


def segment(v):
    """Cos(sqrt(v)), sinc(sqrt(v)) with real continuation across zero."""
    if abs(v) < 1e-7:
        return 1-v/2+v*v/24, 1-v/6+v*v/120
    k = sqrt(abs(v))
    if v > 0:
        return cos(k), sin(k)/k
    return cosh(k), sinh(k)/k


def equation(z, d, c=C, theta=THETA):
    v, w = (z*(1+d))**2-c, (z*(1-d))**2-c
    cv, jv = segment(v)
    cw, jw = segment(w)
    return cv*cw-(v+w)*jv*jw/2-cos(theta)


def reference(l, c=C, theta=THETA):
    return sqrt(c+(pi*l+theta/2)**2)


def quadratic(l, c=C, theta=THETA):
    h = abs(pi*l+theta/2)
    return (c-(c+h*h)*tan(h)/h)/(2*h*h)


def root(l, d, c=C, theta=THETA):
    """Bisection only for the first two roots with disjoint min-max bounds."""
    assert l in (0, -1) and 0 < d < 1
    refs = [reference(j, c, theta) for j in (0, -1, 1)]
    assert all(x/(1-d) < y/(1+d) for x, y in zip(refs, refs[1:]))
    z0 = reference(l, c, theta)
    lo, hi = z0/(1+d), z0/(1-d)
    f = equation(lo, d, c, theta)
    assert f*equation(hi, d, c, theta) < 0
    for _ in range(60):
        mid = (lo+hi)/2
        g = equation(mid, d, c, theta)
        if f*g <= 0:
            hi = mid
        else:
            lo, f = mid, g
    z = (lo+hi)/2
    assert abs(equation(z, d, c, theta)) < 2e-13
    return z


def elements(d, intervals, c=C, theta=THETA):
    """Galerkin energy and mass on [0,2], last nodal value exp(i theta) u_0."""
    assert intervals % 2 == 0
    step = 2/intervals
    grad = np.array([[1., -1.], [-1., 1.]])/step
    mass = np.array([[2., 1.], [1., 2.]])*step/6
    a = np.zeros((intervals, intervals), complex)
    b = np.zeros_like(a)
    for j in range(intervals):
        phase = np.array([1., np.exp(1j*theta) if j == intervals-1 else 1.])
        factor = np.outer(phase.conj(), phase)
        ij = np.ix_([j, (j+1) % intervals], [j, (j+1) % intervals])
        a[ij] += (grad+c*mass)*factor
        b[ij] += ((1+d if j < intervals//2 else 1-d)**2)*mass*factor
    linv = np.linalg.solve(np.linalg.cholesky(b), np.eye(intervals))
    normalized = linv@a@linv.conj().T
    assert np.allclose(normalized, normalized.conj().T, atol=1e-9, rtol=1e-12)
    return np.sqrt(np.linalg.eigvalsh(normalized)[:2])


def pairs(size=256):
    """Positive speeds for the origin graph, with all edges inside [1,size]."""
    speeds = finite(size).speeds
    data = []
    for n in GROUPS:
        a, b = speeds[2*n-2:2*n]
        d, m = (b-a)/(b+a), 2*a*b/(a+b)
        z = np.array([root(l, d) for l in (0, -1)])
        ref = np.array([reference(l) for l in (0, -1)])
        coef = (z/ref-1)/(d*d)
        assert coef[0] < -.49 and coef[1] > 0
        data.append((n, d, m*z/pi, coef))
    return data


def periodic_shifts(holes, pad):
    """One period of bulk offsets. Compute Rayleigh quotients of T-lI."""
    p = prod(holes)
    coords = np.arange(-pad, p+pad, dtype=float)
    t = np.diag(coords)
    for q, hole in holes.items():
        i = np.flatnonzero((coords[:-q]-hole) % q == 0)
        t[i, i+q] = t[i+q, i] = -1/q**2
    vals, vecs = np.linalg.eigh(t)
    l = np.arange(p)
    v = vecs[:, pad+l]
    shifts = np.sum(v*((t@v)-v*l), axis=0)
    assert np.max(abs(vals[pad+l]-l-shifts)) < 1e-11
    return shifts


def coefficient(holes, pad=42):
    """Finite layer formula summing all allowed h, using the odd start rule."""
    delta = periodic_shifts(holes, pad)
    p = len(delta)
    l = 2*np.arange(p)+1
    avg = (delta[l % p]+delta[(l+1) % p])/2
    result = 0j
    for h in range(1, (2*p)//15+1):
        if (2*p) % (15*h) or h % 4 == 2:
            continue
        z = -2j*pi/(15*h)
        # The exponential on l+1/2 without the offsets averages to zero.
        result += cos(h*THETA)*np.mean(np.exp(z*(l+.5))*np.expm1(z*avg))
    return result


def decode(value):
    return int(np.argmax((ROOTS.conj()*value).real))


def all_holes():
    return np.array([coefficient({3: r % 3, 5: r % 5}) for r in range(15)])


def check():
    rows = pairs()
    print("n   d              x0           x-1           coeff0      coeff-1")
    for n, d, xs, coefs in rows:
        print(f"{n:2} {d:.9f} {xs[0]:12.8f} {xs[1]:13.8f} "
              f"{coefs[0]:+.8f} {coefs[1]:+.8f}")
    theory = np.array([quadratic(l) for l in (0, -1)])
    print("Predicted quadratic coefficients:", theory)
    assert max(abs(rows[-1][3]-theory)) < 1e-4
    d = rows[0][1]
    exact = np.array([root(l, d) for l in (0, -1)])
    previous = None
    for count in (32, 64, 128, 256):
        err = elements(d, count)-exact
        print(f"FEM intervals {count:3}: z errors {err[0]:.5e}, {err[1]:.5e}")
        assert min(err) > 0
        if previous is not None:
            assert np.max(abs(err/previous-.25)) < .02
        previous = err

    values = all_holes()
    rotated = values*ROOTS.conj()
    assert [decode(point) for point in values] == list(range(15))
    assert min(rotated.real) > 5e-9 and max(abs(rotated.imag)) < 1e-13
    print("Two layers: correct 15/15. Origin:", values[7])
    print("Max distance from rotated centre:", max(abs(rotated-rotated.mean())))
    # Compute sample absent-layer harmonics directly, without period selection.
    for holes in ({3: 1, 7: 3}, {5: 2, 7: 3}):
        delta = periodic_shifts(holes, 42)
        p = len(delta)
        for h in (1, 2, 3, 7, 14):
            l = 2*np.arange(lcm(p, 15*h))+1
            u = l+.5+(delta[l % p]+delta[(l+1) % p])/2
            assert abs(np.mean(np.exp(-2j*pi*u/(15*h)))) < 1e-13
    spread = 0.
    deviations = []
    for r in range(15):
        for q7 in range(7):
            holes = {3: r % 3, 5: r % 5, 7: q7}
            lo, hi = (coefficient(holes, pad) for pad in (28, 56))
            spread = max(spread, abs(lo-hi))
            assert decode(hi) == r
            assert (hi*ROOTS[r].conj()).real > 5e-9
            deviations.append(abs(np.angle(hi*ROOTS[r].conj())))
            if r == 7 and q7 == 3:
                print("Origin with layer 7:", hi)
    print("Three layers: correct 105/105. Max angle (rad):", max(deviations))
    print("Largest coefficient change between truncations:", spread)
    assert spread < 1e-13


if __name__ == "__main__":
    check()
