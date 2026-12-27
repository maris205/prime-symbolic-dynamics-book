"""§12.200: check the tent autocorrelation and the dyadic scale integral."""
from math import sqrt
import numpy as np


def coefficient(nu=1.):
    root = sqrt(2)
    return (sqrt(nu/2)*(16/15)*(1-1/root)
            * (2/3)*(2*root-1)*(8/15)*(2*root-1))


def H(a):
    # Piecewise form avoids cancellation at zero.
    return np.where(a < .5, a*a*(1-a), 1/6-np.maximum(1-a, 0)**3/3)


def contributions(phase=0., nu=1., order=32):
    """Keep b=2**(j+phase). Integrate over height, speed and group gap."""
    x, w = np.polynomial.legendre.leggauss(order)
    u, w = (1+x)/2, w/2
    gap = np.r_[u, 2-u]
    weights = w[:, None, None]*w[None, :, None]*np.tile(u*w, 2)
    arg = nu*(1+u[:, None, None])*gap/(2*(1+u[None, :, None])**2)
    j = np.arange(-12, 28)
    layers = [np.sum(weights*H(arg*b*b))/b for b in 2.**(j+phase)]
    return j, np.array(layers)


def check():
    def tent(u):
        return np.maximum(0, np.minimum(u, 1-u))

    for a in np.arange(21)/16:
        # Simpson on each polynomial interval is exact.
        cut = np.sort(np.r_[[0, .5, 1], a+np.array([0, .5, 1])])
        f = lambda x: (tent(x)-tent(x-a))**2
        x, y = cut[:-1], cut[1:]
        truth = ((y-x)*(f(x)+4*f((x+y)/2)+f(y))/6).sum()
        assert abs(truth-H(a)) < 1.e-14
    for phase in [0., .25, .5, .75]:
        j, terms = contributions(phase)
        error = terms.sum()-coefficient()
        print(f"phase={phase:.2f} sum={terms.sum():.10f} error={error:+.3g}")
        assert abs(error) < 1.e-6
    print(f"per block={coefficient():.12f}, alpha=1/4 coefficient={coefficient()/3:.12f}")


if __name__ == "__main__":
    check()
