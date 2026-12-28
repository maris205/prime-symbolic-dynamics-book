"""Truncated leading variance profile at alpha=1/4 (section 11.39).

This floating-point plot calculation is separate from the integer proof.
The two sums have periods 2 and 3 in x = log_4(cR/2), respectively.
Requires Python >=3.10 and NumPy.
"""
from math import ceil, log
import numpy as np

OMEGA = (2**1.5-1)*2/3


class Band:
    """Sum over 1 <= k,j <= n, with a log_4 scale selected modulo period."""

    def __init__(self, n, period, signed):
        assert n >= 1 and period in (2, 3)
        self.n, self.period = n, period
        self.k = np.arange(1, n+1, dtype=float)
        self.weights = self.k**-1.5
        sign = np.where(self.k % 2, 1., -1.) if signed else np.ones(n)
        self.s = np.r_[0, np.cumsum(sign*self.weights)]
        self.u = np.r_[0, np.cumsum(sign)]
        self.total = OMEGA*self.weights.sum()*self.s[-1]

    def prefix(self, z):
        """Height integral for the inequality j <= z*t."""
        a = np.minimum(self.n, z.astype(int))
        b = np.minimum(self.n, (2*z).astype(int))
        return (2**1.5*self.s[b]-self.s[a]-z**-1.5*(self.u[b]-self.u[a]))*2/3

    def __call__(self, x):
        """Evaluate the selected bands at multiplier 4**x."""
        p = self.period
        x = x % p
        radius = ceil(log(4*self.n, 4)/p)+1
        value = 0.
        for h in range(-radius, radius+1):
            scale = 4.**(x-p*h)
            if scale*self.n < .5 or scale >= 4*self.n:
                continue
            z = scale*self.k
            value += np.sum(self.weights*(self.prefix(z)-self.prefix(z/4)))
        return value


def direct(n, p, signed, x):
    """Independent small-sum check by intersecting the height intervals."""
    answer = 0.
    for k in range(1, n+1):
        for j in range(1, n+1):
            a = 4**((x+log(k/j, 4)) % p)
            for scale in (a, a/4**p):
                lo, hi = max(1, 1/scale), min(2, 4/scale)
                if hi > lo:
                    sign = -1 if signed and j % 2 == 0 else 1
                    answer += sign*(hi**1.5-lo**1.5)*2/(3*(k*j)**1.5)
    return answer


def profile(x, n=8192):
    """Return G, diagonal D, and the percentage gain at each log height."""
    g, extra = Band(n, 2, True), Band(n, 3, False)
    gain = np.array([g(v) for v in x])
    # The baseline samples cR = 2*lambda, a half-step in log_4.
    diag = .5*(extra.total+np.array([extra(v+.5) for v in x]))
    return gain, diag, 100*gain/(2**1.5*diag)


def check():
    for p, signed in [(2, True), (3, False)]:
        f = Band(11, p, signed)
        for x in np.linspace(-1, 4, 29):
            assert abs(f(x)-direct(f.n, p, signed, x)) < 1.e-12
            assert abs(sum(f(x+i) for i in range(p))-f.total) < 1.e-12


if __name__ == "__main__":
    check()
    x = np.linspace(0, 6, 241)
    for n in (4096, 8192):
        g, d, pct = profile(x, n)
        np.testing.assert_allclose(g[:201]+g[40:], Band(n, 2, True).total,
                                   rtol=0, atol=2.e-11)
        np.testing.assert_allclose(d[:121], d[120:], rtol=0, atol=2.e-11)
        print(f"n={n}, {len(x)} sampled heights, finite sums (estimates only)")
        print("x       G        diagonal   gain (%)")
        for i in range(0, len(x), 40):
            print(f"{x[i]:.0f}   {g[i]:.6f}   {d[i]:.6f}   {pct[i]:.4f}")
        print(f"sampled gain range {pct.min():.4f}% to {pct.max():.4f}%")
