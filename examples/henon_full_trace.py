"""§11.30. Smooth count projection, harmonic speeds from s_j=j, nu=1.

This is a numerical quadrature, without rigorous error bars. The exact
finite-phase coefficients are checked in henon_full.angular_check.
"""
import numpy as np
from henon_full import rev


def probe(R, rate=32):
    """Zero mask, circle, middle (fixed), middle (moving), rotated to positive targets.

    For the moving test R is dyadic and the h=1 stationary rows are in [R,2R).
    """
    assert R >= 4 and R & (R-1) == 0
    alpha = np.sqrt(1+2.**(-((R.bit_length()-1)//2)))
    h = 1/(R*rate)
    u = np.arange(int(0.042*R*rate), int(0.395*R*rate)+1)*h+1
    t = (u-1.22)/.17
    keep = abs(t) < 1
    t, u = t[keep], u[keep]
    w = np.exp(1-1/(1-t*t))
    dw = w*(-2*t/.17)/(1-t*t)**2
    y = R*u
    J = h*np.sum(np.sqrt(u)*w)
    def weight(a):
        return np.sqrt(a)*(2j*np.pi*a*R*w-dw)*np.exp(-2j*np.pi*a*y)
    kernel = np.stack([weight(1), weight(alpha)])
    kernel *= h*np.exp(-2j*np.pi/8)/(J*R**1.5)
    nmax = int(y[-1]**2/2)+2
    ns = np.arange(2, nmax+1)
    scale = np.exp2(np.floor(np.log2(ns))).astype(int)
    b = np.array([rev(n-M, int(M).bit_length()-1) for n, M in zip(ns, scale)])
    phi = np.exp(2j*np.pi*b/scale)/np.pi
    signs = 1-2*(ns%2)
    k = np.floor(np.log2(ns)/2).astype(int)
    extra = np.where(k > 0, 1-2*((ns >> k) % 2), 1)
    inv = ((4*ns-1)/(2*(2*ns-1)*(2*ns)))**2
    value = np.zeros(4, complex)
    for pos in range(0, len(y), 24):
        sl = slice(pos, pos+24)
        end = min(len(ns), int(y[sl][-1]**2/2)+1)
        L = 2*np.sqrt(np.maximum(0, y[sl, None]**4*inv[:end]-1))
        v = np.floor(L*scale[:end]+.5)/scale[:end]
        f = v % 1
        rows = signs[:end]*np.minimum(f, 1-f)*(1-2*(v.astype(int)%2))
        tri = np.sum(rows, axis=1)
        mid = np.sum(rows*extra[:end], axis=1)
        circ = np.sum(np.sin(np.pi*v)*phi[:end], axis=1)
        value += (kernel[0, sl] @ tri, kernel[0, sl] @ circ,
                  kernel[0, sl] @ mid, kernel[1, sl] @ mid)
    # Remove the stationary phase and the model-specific rotations.
    return value*np.exp(-2j*np.pi/8)*np.array([1, -1j, 1, 1j])


if __name__ == "__main__":
    print("targets", 4/np.pi, 2/np.pi, 0, 8/np.pi**2)
    for R in (8, 16, 32, 64, 128):
        for rate in (16, 32):
            print("R, rate", R, rate, *probe(R, rate), flush=True)
