"""Finite shifted-ray tests for relay detection. Python 3.10+ and NumPy.

The target frequency is f. Write a=f/q'=bd/c with receiver period M=dP.
The spatial condition is b | nJ. Crucially, c | n is NOT imposed:
k/a can miss n exactly while nearby k still belong to the packet.
"""
from math import gcd
import numpy as np


RHO, D, A, W = 1/64, 8, 100, 6
J = np.arange(80-W+1, 80+W)
WEIGHTS = (1-abs(J-80)/W)/W
# b, d, c, P. The last three have no exact central harmonic for 1 <= n < D.
CASES = ((1, 101, 1, 3), (2, 211, 1, 5), (5, 257, 3, 1),
         (7, 337, 5, 1), (1, 65537, 257, 1), (11, 10007, 1009, 1),
         (19, 65537, 4099, 1))


def e(x):
    return np.exp(2j*np.pi*np.remainder(x, 1))


def centered(x):
    return (x+.5) % 1-.5


def fejer(width, x):
    y = centered(x)
    return width*(np.sinc(width*y)/np.sinc(y))**2


def shifted(n, a, theta):
    """The triangular Fourier packet and a summable pointwise envelope."""
    R = a*RHO
    k = np.arange(np.floor(a*n-R), np.ceil(a*n+R)+1, dtype=np.int64)
    w = np.maximum(0., 1-abs(k/a-n)/RHO)
    s = e(theta[:, None]*k) @ w
    # The trivial bound and the sum of the absolute second differences.
    assert np.all(abs(s) <= 8*R/(1+R*abs(centered(theta)))**2 + 1.e-10)
    return s, k[w > 0], w[w > 0]


def spatial(b, n, x):
    """Normalized spatial mean, root-of-unity expansion and unsigned majorant."""
    step = b//gcd(b, n)
    y = n*(.5-x)
    valid = J % step == 0
    z = y[:, None]+np.arange(step)/step
    kernels = fejer(W, z)/W
    direct = e(y[:, None]*J[valid]) @ WEIGHTS[valid]
    roots = (kernels*e(80*z)).mean(axis=1)
    major = kernels.mean(axis=1)
    assert np.max(abs(direct-roots)) < 2.e-10
    assert np.all(abs(direct) <= major+2.e-10)
    return major, np.max(abs(direct-roots))


def spatial_grid(b, d, c, P):
    """Recover every spatial coefficient of the positive envelope by FFT."""
    M, a = d*P, b*d/c
    assert a > 2*D*W
    s = np.arange(M)
    actual = np.zeros(M)
    coeff = np.zeros(M, complex)
    for n in range(1, D):
        for l in range(1-W, W):
            if n*l % b:
                continue
            j = n*l*c*P//b
            assert 2*abs(j) < M
            coeff[-j] += 2*(1-abs(l)/W)*e(n*l*(.5-.5/a))/W
        # Use the independent, positive root average on the whole grid.
        y = n*(.5-(s+.5)/a)
        step = b//gcd(b, n)
        for t in range(step):
            actual += 2*fejer(W, y+t/step)/(W*step)
    assert abs(actual.mean()-2*(D-1)/W) < 2.e-10
    return np.max(abs(np.fft.fft(actual)/M-coeff))


def check(case, rng):
    b, d, c, P = case
    assert gcd(b*d, c) == gcd(b, P) == 1
    M, f, q = d*P, 3*b*d, 3*c
    a, R = f/q, RHO*f/q
    assert R >= 1 and np.isclose(WEIGHTS.sum(), 1)
    size = 129
    U, phi0, phi = rng.random((3, size))
    # Preserve the low bits of the common angle at the largest winding.
    U = np.floor(U*2**24)/2**24
    s = rng.integers(M, size=size)
    u = rng.uniform(1.2, 1.4, size)
    # Include the spike and several samples on its flanks.
    phi[:9] = (-q*U[:9]+np.arange(-4, 5)/(8*R)) % 1
    phi = np.round(phi*2**30)/2**30
    angle, x = (q*U+phi) % 1, (s+.5)/a

    # The n=0 slice is a convex combination of integer Fejer kernels.
    zero, _, _ = shifted(0, a, angle)
    m = int(R)
    interp = (m*(m+1-R)*fejer(m, angle)+(m+1)*(R-m)*fejer(m+1, angle))/R
    assert np.max(abs(zero-interp)) < 1.e-10 and zero.real.min() > -1.e-10
    grid = np.arange(2*m+5)/(2*m+5)
    assert abs(shifted(0, a, grid)[0].mean()-1) < 1.e-10

    raw = np.zeros((size, len(J)), complex)
    packet = np.zeros_like(raw)
    major = np.zeros(size)
    central, neighbors, error = 0, 0, 0.
    for n in range(1, D):
        kernel, k, weights = shifted(n, a, angle)
        j_num = n*J*M*c
        valid = j_num % (b*d) == 0
        assert np.array_equal(valid, n*J % b == 0)
        j = j_num[valid]//(b*d)
        y = k/a
        omega = k*q
        delta = y[:, None]*(n*J[valid])
        assert np.all(k[:, None]*j*f == n*J[valid]*omega[:, None]*M)
        assert np.all((0 < k) & (abs(y-n) < RHO))
        mid = omega == n*f
        central += mid.sum()*len(j)
        neighbors += (~mid).sum()*len(j)
        # Time reparametrization makes all addresses in this column equal.
        t = (u[:, None, None]**2/A)*(n/y[:, None])*J[valid]
        assert np.all((1 <= t) & (t <= 2))
        address = k[:, None]*np.sqrt(A*t/delta)
        assert np.allclose(address, a*u[:, None, None], rtol=2.e-13)

        # Direct positive-U receiver modes times the conjugate target.
        w = 2*(1-n/D)
        spatial_phase = e(-(s[:, None]+.5)*j/M)
        target = e(-n*(phi0[:, None]-J[valid]/2))
        modes = e(phi[:, None]*k)*e(U[:, None]*(omega-n*f))
        raw[:, valid] += w*(modes @ weights)[:, None]*spatial_phase*target
        collapsed = kernel*e(-n*f*U)*e(-n*phi0)
        packet[:, valid] += w*collapsed[:, None]*e(n*(.5-x[:, None])*J[valid])
        upper, err = spatial(b, n, x)
        major += 2*upper
        error = max(error, err)

    if c >= D:
        assert central == 0 and neighbors > 0
    relative = np.max(abs(raw-packet))/(1+np.max(abs(packet)))
    # Negative n and k supply the complex conjugates. Restore n=0 only once.
    psd = packet.real+zero.real[:, None]
    assert psd.min() >= -2.e-9
    negative = np.maximum(0, -(packet.real @ WEIGHTS))
    cap = np.minimum(1, major)
    assert np.all(negative <= 8*R*cap/(1+R*abs(centered(angle)))**2+1.e-9)
    return central, neighbors, relative, psd.min(), error, spatial_grid(*case)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    rng = np.random.default_rng(12620)
    rows = np.array([check(case, rng) for case in CASES])
    assert rows[:, 2].max() < 2.e-9 and rows[:, 5].max() < 2.e-10
    print("Cases, exact (n,J,k) and shifted triples:", len(rows), *rows[:, :2].sum(0).astype(int))
    print("Shifted triples with c >= D:", int(rows[-3:, 1].sum()))
    print("Max relative remodulation error, minimum restored sum:",
          rows[:, 2].max(), rows[:, 3].min())
    print("Max root-filter and spatial FFT errors:", *rows[:, 4:].max(0))
