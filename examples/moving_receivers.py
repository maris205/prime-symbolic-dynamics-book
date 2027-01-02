"""Two moving receivers on a common fractional frequency band.

Spatial DFTs use the full half-grids. The angular quadrature integrates each
conditional probability law before amplitudes at equal frequencies are added.
The reported energy is for this finite band, not the full variance.
"""
from argparse import ArgumentParser
from math import gcd, prod
import numpy as np

G, P, Q, C = 375017, 3, 5, 11
J, N0, M, ACTIVE = 1, 7, 2, .5
F = 8*P*Q*G
GRID = 2048
OFFSETS = np.arange(2-2*M, 2*M-1)
ORDERS = N0+OFFSETS
SIGNS = np.array([1, -1])
# Name, early layer distance, period, angular multiplier, spatial index.
ENDS = (("A", 3, P*G, 8*P, J), ("B", 6, Q*G, Q, 8*J))


def wave(x):
    return np.exp(2j*np.pi*x)


def spatial(period, j):
    """Evaluate the two signed masks at j and a control at j+1."""
    result = np.zeros((2, 2), dtype=complex)
    for lo in range(0, period, 65536):
        x = (np.arange(lo, min(lo+65536, period))+.5)/period
        weights = ACTIVE/2*(1+SIGNS[:, None]*np.cos(2*np.pi*j*x))
        for row, probe in enumerate((j, j+1)):
            result[row] += (weights*wave(-probe*x)).sum(axis=1)/period
    return result


def angular(ell, orientation):
    """Column-class integrals for the two angular sides and both signs."""
    x = np.arange(GRID)*ell/GRID
    fejer = abs(sum(wave(i*x) for i in range(M)))**2/M
    density = fejer**2/np.mean(fejer**2)
    rho = density*(1+orientation*SIGNS[:, None]*np.cos(2*np.pi*N0*x))
    coeff = np.fft.ifft(rho, axis=1)
    lookup = SIGNS[:, None]*ell*ORDERS
    return coeff[:, lookup], rho.min(), np.max(abs(coeff[:, 0]-1))


def envelope():
    """Convolution reference independent of the quadrature grid."""
    v = 1-abs(np.arange(1-M, M))/M
    return np.convolve(v, v)/np.dot(v, v)


def receiver(name, h, period, ell, j):
    k = ell*ORDERS
    # A follows F/8 and B follows F.
    target = F//8 if name == "A" else F
    q, rem = divmod(target*C, period)
    if rem:
        raise ValueError("nonintegral winding")
    delta = k*j/period
    scale = period/C
    position = k[:, None]*np.sqrt(5*np.array([1., 2.])/(4*delta[:, None]))
    u = 2**h*position/scale
    first = int(np.floor(np.log2(scale)))-h
    masks = spatial(period, j)
    z = []
    worst = 0.
    for orientation in SIGNS:
        coeff, low, err = angular(ell, orientation)
        # Dimensions after contraction: spatial probe, angular side, offset.
        main, control = np.einsum("ps,stv->ptv", masks, coeff)
        worst = max(worst, err, -low, np.max(abs(control)))
        z.append(main)
    return dict(name=name, h=h, q=q, period=period, k=k, j=j, omega=k*q,
                delta=delta, u=u, first=first, position=position, z=np.array(z),
                error=worst)


def compute():
    a, b = [receiver(*spec) for spec in ENDS]
    # Sign, angular side, offset. Average over the two equally likely signs.
    # Both sides have identical energy, so use their mean as the unit.
    def energy(z):
        return np.mean(np.sum(abs(z)**2*a["delta"]**(-1.5), axis=-1))

    unit = energy(a["z"])
    same = energy(a["z"]+b["z"])
    independent = energy(a["z"][:, None]+b["z"][None, :])
    opposite = energy(a["z"]+b["z"][::-1])
    ratios = np.array([same, independent, opposite])/unit
    reference = SIGNS[:, None, None]*ACTIVE/4*envelope()
    worst = max(max(end["error"], np.max(abs(end["z"]-reference))) for end in (a, b))
    return dict(a=a, b=b, unit=unit, ratios=ratios, error=worst,
                residual=np.max(abs(a["z"]+b["z"][::-1])))


def check_layer_bands():
    """Check the candidate layer distances by exact integer comparisons."""
    primes = (1009, 1013, 1019, 1021, 1031)
    base = primes[-1]
    divisors = [prod(p for i, p in enumerate(primes) if mask >> i & 1)
                for mask in range(1 << len(primes))]
    observed, count = set(), 0
    for a in range(3):
        for small in (9, 11, 13, 15):
            denominator = small*base**a
            for i, d in enumerate(divisors):
                if gcd(d, denominator) != 1:
                    continue
                for j, early in enumerate(divisors):
                    # A = d/(early*denominator). Take the extreme u in the
                    # address interval. The floor can change by at most one.
                    divisor = early*denominator*200
                    left = (201*d//divisor).bit_length()-1
                    right = (202*d//divisor).bit_length()-1
                    for n in range(max(3, left), right+1):
                        power = i.bit_count()-j.bit_count()-a
                        assert power > 0
                        # The log2 denominators are in [3,4) modulo log2(base).
                        # log2(12) is within 1/2 of each of the four offsets.
                        assert 12*2**n <= 8*base**power
                        assert base**power <= 8*12*2**n
                        observed.add(n)
                        count += 1
    assert count and len(observed) > 1
    print("Candidate distances (n >= 3), cases:", sorted(observed), count)


def check(data):
    a, b = data["a"], data["b"]
    assert gcd(P, Q) == gcd(C, P*Q*G) == gcd(C, J) == 1
    assert N0 > 4*M-4 and GRID > 2*max(row[3] for row in ENDS)*ORDERS.max()
    np.testing.assert_array_equal(a["omega"], b["omega"])
    np.testing.assert_array_equal(a["k"]*a["j"]*b["period"],
                                  b["k"]*b["j"]*a["period"])
    assert a["first"] > b["first"]+1
    for end in (a, b):
        np.testing.assert_array_equal(end["k"]*end["j"]*F*C,
                                      end["omega"]*end["period"]*8*J)
        assert end["j"] % C and 1 < end["u"].min() <= end["u"].max() < 2
        # Position increases with t. Endpoints certify the whole interval.
        assert np.all((2**end["first"] <= end["position"])
                      & (end["position"] < 2**(end["first"]+2)))
    np.testing.assert_allclose(a["u"], b["u"], atol=1.e-13, rtol=0)
    np.testing.assert_allclose(data["ratios"], [4., 2., 0.], atol=1.e-12, rtol=0)
    assert max(data["error"], data["residual"]) < 1.e-12
    check_layer_bands()
    print("Checks passed.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    data = compute()
    print("G P Q C F:", G, P, Q, C, F)
    for end in (data["a"], data["b"]):
        print(end["name"], "period, q, j, k:", end["period"], end["q"], end["j"], end["k"])
        print("layer pair, normalized address range:", (end["first"], end["first"]+1),
              end["u"].min(), end["u"].max())
    print("v, omega, delta, A+, B- (positive angular side)")
    for row in zip(OFFSETS, data["a"]["omega"], data["a"]["delta"],
                   data["a"]["z"][0, 0].real, data["b"]["z"][1, 0].real):
        print(*row)
    print("max amplitude/control/normalization error:", data["error"])
    print("max opposite residual:", data["residual"])
    print("single-end energy, same/independent/opposite ratios:", data["unit"], data["ratios"])
    if args.check:
        check(data)
