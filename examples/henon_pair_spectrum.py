"""Section 12.21: cyclic, full-wheel checks at u=1 with the adjacent-pair schedule.

Python 3.10+, NumPy and sibling scripts. These are floating-point identities
at depth n=48. No random translation is sampled and no limiting spectrum is
inferred from these short wheels. Run without -O to retain all checks.
"""

import numpy as np

from henon_pair_boundary import raw_defect
from henon_pair_scaling import ROUNDS, primes
from henon_sieve_local import log_steps
from primorial_phase import wheel


# Independent interval bounds for the full-wheel mean from section 11.10.
BOUNDS = {7: (.009809480, .009810893), 11: (-.007345534, -.007344121),
          13: (.000769392, .000770804), 17: (-.000138927, -.000137514)}
LENGTHS = (1, 2, 4, 8, 16)


def cyclic_logs(bits, phase):
    """Raw steps, cyclic even at the seam. Both updates use the old y and slope."""
    raw = np.empty(2*len(bits), dtype=np.int8)
    raw[::2] = np.where(bits, phase, -1)
    raw[1::2] = np.where(bits, -phase, -1)
    c = np.full(raw.size, 6.)
    c[::2] -= .1*(bits & np.roll(bits, 1))
    y = raw*.5
    slope = np.zeros_like(y)
    for _ in range(ROUNDS):
        slope = np.roll(1/(-2*c*y - slope), 1)
        y = raw*np.sqrt((1 - np.roll(y, 1) - np.roll(y, -1))/c)
    g = -2*c*y - slope
    assert np.min(np.abs(g)) >= 44/15
    return np.log(np.abs(g))


def readings(z, lags, h):
    """Compute r, A, w independently of the Fourier identities under test."""
    e, count = wheel(primes(z))
    M = len(e)
    bits = np.gcd(2*np.arange(M)+1, M) == 1
    w = e * bits
    np.testing.assert_array_equal(2*w, e - np.roll(e, -1))
    assert w[0] == 1 and w.sum() == 0
    plus, minus = (cyclic_logs(bits, sign*e) for sign in (1, -1))
    if z == 7:
        for sign, logs in ((1, plus), (-1, minus)):
            ref = log_steps(list(map(int, bits)), sign, ROUNDS)
            np.testing.assert_allclose(logs, ref, rtol=0, atol=2e-14)
    r = .5*(plus-minus).reshape(M, 2).sum(axis=1)
    a = sum(coeff*np.roll(w, lag) for lag, coeff in zip(lags, h))
    return count/M, e, w, a, r


def check(z, lags, h):
    rho, e, w, a, r = readings(z, lags, h)
    M = len(e)
    delta = np.roll(a, -1)-a
    v = np.stack([r, r-delta, delta])
    theta = 2*np.pi*np.fft.fftfreq(M)
    forward = np.expm1(1j*theta)
    kernel = np.zeros(M)
    np.add.at(kernel, lags % M, h)
    # Unnormalized FFT of the filter, normalized Fourier coefficients of data.
    hhat = np.fft.fft(kernel)
    ehat, what, ahat = np.fft.fft([e, w, a], axis=1)/M
    hats = np.fft.fft(v, axis=1)/M
    raw, corrected, diff = hats
    multiplier_error = max(float(np.max(np.abs(err))) for err in (
        what + .5*forward*ehat,
        ahat - hhat*what,
        diff - forward*ahat,
        raw - corrected - forward*hhat*what,
    ))
    D = float(r.mean())
    lo, hi = BOUNDS[z]
    assert lo < D < hi
    zero_error = float(np.max(np.abs([what[0], ahat[0], diff[0],
                                     raw[0]-D, corrected[0]-D, hhat[0]-h.sum()])))
    assert max(multiplier_error, zero_error) < 2e-14

    # Square three moving sums in real space. Independently weight every
    # Fourier power by the Fejer kernel. Check versions with and without DC.
    power = (np.abs(hats)/rho)**2
    sums = v.copy()
    parseval_error = 0.
    print(f"z={z:2d} M={M:6d}  D={D:+.12g}  multiplier={multiplier_error:.3g}  DC={zero_error:.3g}")
    print("  H    raw          corrected    endpoint     DC in raw and corrected")
    for H in LENGTHS:
        if H > 1:
            sums += np.roll(sums, -H//2, axis=1)
        b = np.roll(a, -H)-a
        np.testing.assert_allclose(sums[2], b, rtol=0, atol=2e-14)
        np.testing.assert_allclose(sums[0]-b, sums[1], rtol=0, atol=2e-14)
        fejer = H*(np.sinc(H*theta/(2*np.pi))/np.sinc(theta/(2*np.pi)))**2
        direct = (sums**2).mean(axis=1)/(H*rho**2)
        spectral = np.sum(power*fejer, axis=1)
        no_dc = np.sum(power[:, 1:]*fejer[1:], axis=1)
        dc = H*(D/rho)**2
        parseval_error = max(parseval_error, float(np.max(np.abs(direct-spectral))),
                             float(np.max(np.abs(direct-no_dc-[dc, dc, 0.]))))
        print(f"{H:3d}  {direct[0]:.9f}  {direct[1]:.9f}  {direct[2]:.9f}  {dc:.8g}")
    assert parseval_error < 2e-13
    print(f"  max Fejer error {parseval_error:.3g}")


def main():
    f = raw_defect()
    lags = (np.arange(-ROUNDS+1, ROUNDS, 2)+1)//2
    h = .5*f[1::2]
    assert np.max(h) < 2e-14 and h[lags == 1].item() < 0 and h.sum() < 0
    print(f"n={ROUNDS}  B0={h.sum():.12f}  C_end={2*np.sum(h*h):.12f}")
    print("All energies use H*rho^2 in the denominator.")
    for z in BOUNDS:
        check(z, lags, h)


if __name__ == "__main__":
    main()
