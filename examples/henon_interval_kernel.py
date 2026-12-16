"""Numerical check of §12.84 (4), independent of the moment formulas in (9).

Python 3.10+ and NumPy. All tolerances are empirical checks on binary64
quadrature and asymptotics. They are not rigorous enclosures of the root.
"""
from math import sqrt

import numpy as np


class Rule:
    """Split Gauss-Legendre quadrature with a sin² change at both endpoints."""

    def __init__(self, order):
        z, w = np.polynomial.legendre.leggauss(order)
        u = np.pi * (z + 1) / 4
        self.nodes = np.sin(u)**2
        self.weights = (np.pi / 4) * np.sin(2*u) * w

    def mesh(self, edges):
        width = np.diff(edges, axis=-1)[..., None]
        x = edges[..., :-1, None] + width * self.nodes
        return x, width * self.weights

    def kernel(self, c):
        """K(c). Split t at 1 and y at 1/2, and both at the moving root."""
        c = abs(c)
        z = c*c
        t, wt = self.mesh(np.unique([0., 1., 2., min(2., z/2), min(2., z/4)]))
        y0 = np.minimum(1., z/(4*t))
        bounds = np.sort(np.stack([0*t, 0*t + .5, 0*t + 1, y0], axis=-1))
        y, wy = self.mesh(bounds)
        density = np.where(y <= .5, 1 - 1.5*y, (1-y)**2/np.maximum(1., 2*y))
        q = 4*t[..., None, None]*y
        bracket = np.sqrt(z+q) + np.sqrt(np.maximum(0., z-q)) - 2*c
        if c > 0:
            # Rationalize the difference to resolve the c^(-7) correction.
            mask = q <= z
            a = q[mask]
            bracket[mask] = -2*a*a / (
                (z + np.sqrt((z-a)*(z+a))) * (bracket[mask] + 4*c))
        inner = (wy*density*bracket).sum(axis=(-1, -2))
        return float((wt*np.minimum(t, 2-t)*inner).sum() / 4)

    def root(self):
        a, b = 0., sqrt(8/3)
        assert self.kernel(a) > 0 > self.kernel(b)
        for _ in range(48):
            m = (a+b)/2
            if self.kernel(m) > 0:
                a = m
            else:
                b = m
        return (a+b)/2

    def moments(self, root):
        """Integrate K and cK on [0, infinity), using u=1/c above c=4."""
        c, w = self.mesh(np.array([0., root, sqrt(2), 2., sqrt(8), 4.]))
        u, v = self.mesh(np.array([0., .25]))
        c = np.r_[c.ravel(), 1/u.ravel()]
        w = np.r_[w.ravel(), (v/u**2).ravel()]
        mass = w * np.array([self.kernel(x) for x in c])
        return mass[c < root].sum(), mass[c >= root].sum(), np.dot(c, mass)


def experiment(order):
    rule = Rule(order)
    k0, root = rule.kernel(0.), rule.root()
    pos, neg, first = rule.moments(root)
    limit = -2*first/k0
    c = 64.
    tail3 = c**3 * rule.kernel(c)
    tail7 = c**4 * (tail3 + 7/192)
    print(f"order {order:2}  c*={root:.12f}  K(0)={k0:.12f}  V_inf={limit:.12f}")
    print(f"  positive={pos:.12f}  negative={neg:.12f}  sum={pos+neg:.3g}")
    print(f"  c={c:g}  c^3 K={tail3:.12f}  c^7 (K+7/(192 c^3))={tail7:.12f}")
    return np.array([root, k0, limit, pos, neg, tail3, tail7])


def main():
    coarse, fine = experiment(24), experiment(48)
    assert np.max(abs(fine-coarse)) < 1.e-7
    assert abs(fine[0]-coarse[0]) < 1.e-10
    _, k0, limit, pos, neg, tail3, tail7 = fine
    assert abs(k0 - 16*(5*sqrt(2)-6)/225) < 1.e-10
    assert abs(limit - (28+12*sqrt(2))/49) < 1.e-9
    assert pos > 0 > neg and abs(pos+neg) < 1.e-10
    assert abs(tail3 + 7/192) < 1.e-8 and abs(tail7 + 31/384) < 1.e-7
    print("Numerical checks passed (absolute tolerances in main).")


if __name__ == "__main__":
    main()
