"""Finite checks of the cone construction in §§12.454 and 12.458.
The grid model verifies the signs and frequency support, not an asymptotic bound.
"""
import numpy as np


def verify_words():
    # Row-dependent trigonometric masks. A non-integer scaled frequency
    # is included at either edge of every interval, not just the zeros.
    a, m0 = 131072, 1365
    gamma = (2*m0+1)/(2*a)
    t0 = 1/(3*gamma)
    for L in (1, 2, 4):
        base = np.array([1], dtype=np.int64)
        for _ in range(L):
            base = np.convolve(base, [1, 1, 1])
        k = (2.**np.arange(7)[:, None] + np.linspace(-.01, .01, 101))*t0
        z = np.exp(2j*np.pi*k*gamma)
        for b in (3, 5, 9):
            extra = np.zeros(6*b+1, dtype=np.int64)
            extra[[0, b, 6*b]] = 1
            poly = np.convolve(base, extra)
            assert poly[::2].sum()-poly[1::2].sum() == 1
            assert poly.sum() == 3**(L+1)
            got = np.polynomial.polynomial.polyval(z, poly)
            assert np.max(abs(got)) <= 3*.05**L
            assert np.max(abs(got-(1+z+z*z)**L*(1+z**b+z**(6*b)))) < 1e-10
    print("Three last-digit rules, 3 depths, 7 dyadic windows checked")


def finite_cone(size=512):
    # One angular stratum, C=43, a=86 and X_l=4/43.
    j = np.rint(np.fft.fftfreq(size)*size).astype(int)
    x = np.arange(size)/size
    n, h = 4, 8

    def bump(width):
        # Sample the three translates of the normalized squared Fejer kernel.
        def one(y):
            y = (y+.5) % 1-.5
            return (width*(np.sinc(width*y)/np.sinc(y))**2)**2
        f = sum(one(x+d/(2*width)) for d in (-1, 0, 1))
        return f/f.mean()

    def flat(width):
        # A piecewise linear cutoff suffices for the finite support identities.
        return np.clip(2-abs(j)/width, 0., 1.)

    mu = np.zeros((size, size))
    for s in range(11):
        mu[(43*s+3) % size, (71*s*s+31*s+1) % size] += size**2/11
    old = np.fft.fft2(mu)

    def convolve(f):
        return np.fft.ifft2(old*np.fft.fft2(f)/size**2).real

    for T in (2, 4, 8):
        bx, bu = bump(n), bump(T*h)
        dx, du = (np.fft.ifft(flat(w)).real*size for w in (T*n, T*h))
        p0 = np.outer(bx, bu)
        p1 = np.outer(bx, np.fft.ifft(flat(4*h)*np.fft.fft(bu)).real)
        p2 = np.outer(dx, du)
        factor = 1.01*np.max(abs(p2)/p0)
        smooth = convolve(p1)
        cap = np.max(smooth, axis=0)
        add = factor*(cap-smooth)+convolve(factor*p0-p2)
        assert np.min(add) >= -1e-10
        assert abs(add.mean()-(factor*cap.mean()-mu.mean())) < 1e-9
        gamma = np.outer(flat(T*n), flat(T*h))
        measured = np.fft.fft2(mu+add)
        expected = old*(1-gamma)
        space, angle = j[:, None], abs(j[None, :])
        mask = ((space > 0) & (space % 43 != 0) &
                (angle >= 1.96*space) & (angle <= 2.12*space))
        err = abs(measured-expected)/size**2
        assert err[mask].max() < 1e-9
        zero = mask & (space <= T*n/2)
        assert abs(measured[zero]).max()/size**2 < 1e-9
        # Without angular subtraction, the low-frequency correction reappears.
        omitted = np.fft.fft2(mu+add+factor*smooth)
        assert abs(omitted[zero]).max()/size**2 > .01
        print(f"T={T}  grid={size}  min added density={add.min():.5f}  "
              f"cone modes={mask.sum()}  identity error={err[mask].max():.3e}")


if __name__ == '__main__':
    verify_words()
    finite_cone()
