"""Exact conditional variance on a finite cone for two whole-root rules.

No Monte Carlo trials. All packets have independent seeds. A packet either
locks all P roots to one draw, or samples one quantile in every stratum with
a common cyclic offset and a sieve-dependent permutation. We do not include
the squared mean, any old wave or the rest of the counting spectrum.
"""
from argparse import ArgumentParser
import numpy as np

P, C, PACKETS = 17, 43, 240
A = 240*C
G = A*C
M = P*G
B = PACKETS/G
N = P*A//C
H, J, W = 4100, 10, 16
V = np.arange(P)
MODES = ("locked", "stratified")


def wave(x):
    return np.exp(2j*np.pi*x)


def record():
    address = 2*(2**16+np.arange(15))+7
    return (address % 3 == 0).astype(int)+(address % 5 == 0)


def locations(packet):
    return ((packet*P+V)*(G//PACKETS)+.5)/M


def strata(c, offset):
    return ((1+c)*V+offset) % P


def quantile(y):
    return np.where(y <= .75, 2*y/3, 2*y-1)


def moments(k):
    """Rows are angular orders; columns are conditional means by stratum."""
    a, b = V/P, (V+1)/P
    t = np.asarray(k)[:, None]/P
    result = np.zeros((len(k), P), complex)
    for left, right in [(a, np.minimum(b, .75)), (np.maximum(a, .75), b)]:
        width = np.maximum(right-left, 0.)
        result += (P*width*wave(t*quantile((left+right)/2))
                   *np.sinc(t*(quantile(right)-quantile(left))))
    return result


def packet_variance(k, j, mode):
    """Return Var(Z) / (B/M), including half-cell positions.

    A packet translation in x contributes only a unit factor. The remaining
    three packet types occur in proportions 8/15, 6/15, 1/15.
    """
    m = moments(k)
    z = wave((k[:, None] % P)*V/P-j*locations(0))
    mean = m.mean(axis=1)
    if mode == "locked":
        return abs(z.sum(axis=1))**2*(1-abs(mean)**2)/P
    if mode != "stratified":
        raise ValueError(mode)
    # Given the cyclic offset the within-stratum jitters are independent.
    variance = (1-abs(m)**2).sum(axis=1)
    for c, weight in enumerate(np.bincount(record())/15):
        for offset in range(P):
            shift = (z*(m[:, strata(c, offset)]-mean[:, None])).sum(axis=1)
            variance += weight*abs(shift)**2/P
    return variance/P


def compute():
    result = {}
    for mode in MODES:
        rows = []
        for j in range(1, J):
            k = np.arange(N*j, 101*N*j//100+1)
            var = packet_variance(k, j, mode)
            # Var(Z) = B/M times the normalized packet variance above.
            cost = var*(k*j/M)**(-1.5)/(M*C)
            rows.append([cost[k % P == 0].sum(), cost[k % P != 0].sum()])
        result[mode] = np.array(rows)
    return result


def fejer(n, t):
    return abs(wave(np.arange(n)*t[..., None]).sum(axis=-1))**2/n


def check_kernel(mode):
    """Direct Fourier sum and the two nonnegative kernels for packet 3."""
    x = locations(3)
    c = record()[3]
    u = (quantile(.5) if mode == "locked" else
         quantile((strata(c, 4)+(V+.5)/P)/P))
    phi = (V+u)/P
    j = np.arange(1-J, J)[:, None]
    ell = np.arange(1-W, W)[None, :]
    k = H*j+ell
    amp = wave(k[..., None]*phi-j[..., None]*x).sum(axis=-1)
    terms = (1-abs(j)/J)*(1-abs(ell)/W)*abs(amp)**2
    dphi = phi[:, None]-phi
    dx = x[:, None]-x
    pairs = fejer(J, H*dphi-dx)*fejer(W, dphi)
    diagonal = J*W*P
    np.testing.assert_allclose(terms.sum(), pairs.sum(), rtol=1.e-10)
    assert terms.sum() >= diagonal-1.e-6
    assert np.all((k[J:] >= j[J:]*N) & (100*k[J:] <= 101*j[J:]*N))
    zero = terms[J-1].sum()
    positive = terms[J:].sum()
    np.testing.assert_allclose(2*positive+zero, terms.sum(), rtol=1.e-12)
    print(mode, "Fejer total, diagonal, j=0, j>0:",
          terms.sum(), diagonal, zero, positive)


def check_positions():
    """Second moments by direct covariance, using all 240 spatial packets."""
    worst = 0.
    for j in (1, J-1):
        for k in (N*j, N*j+1, 101*N*j//100):
            m = moments(np.array([k]))[0]
            z = wave((k % P)*V/P-j*locations(np.arange(PACKETS)[:, None]))
            baseline = abs(m.mean()*z.sum(axis=1))**2
            for mode in MODES:
                second = abs(z.sum(axis=1))**2
                if mode == "stratified":
                    for c in range(3):
                        selected = record()[np.arange(PACKETS) % 15] == c
                        perms = np.stack([m[strata(c, d)] for d in range(P)])
                        covariance = perms.T @ perms.conj()/P
                        np.fill_diagonal(covariance, 1.)
                        block = z[selected]
                        second[selected] = ((block @ covariance)*block.conj()).sum(axis=1).real
                value = (second-baseline).mean()/P
                reference = packet_variance(np.array([k]), j, mode)[0]
                worst = max(worst, abs(value-reference))
    print("max direct packet covariance error:", worst)
    assert worst < 1.e-12


def check(data):
    assert G % PACKETS == 0 and PACKETS % 15 == 0 and N*C == P*A
    assert np.bincount(record()).tolist() == [8, 6, 1]
    for c in range(3):
        table = np.array([strata(c, offset) for offset in range(P)])
        np.testing.assert_array_equal(np.sort(table, axis=0), np.broadcast_to(V[:, None], table.shape))
        np.testing.assert_array_equal(np.sort(table, axis=1), np.broadcast_to(V, table.shape))
    # Independent integral in u against the piecewise-constant density.
    k = np.arange(0, 101*N*(J-1)//100+1)
    t = k/P
    target = (.75*wave(t/4)+.25*wave(3*t/4))*np.sinc(t/2)
    error = abs(moments(k).mean(axis=1)-target).max()
    print("max marginal Fourier error:", error)
    assert error < 1.e-11
    check_positions()
    for mode in MODES:
        check_kernel(mode)
        assert np.all(data[mode] >= 0)
    assert np.all(data["stratified"][:, 0] < data["locked"][:, 0])
    assert np.all(data["stratified"][:, 1] > data["locked"][:, 1])
    print("Checks passed.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    data = compute()
    print("P C a G M B N:", P, C, A, G, M, B, N)
    print("classes:", record())
    for mode, rows in data.items():
        print(mode, "j, multiples, nonmultiples, total")
        for index, row in enumerate(rows, start=1):
            print(index, *row, row.sum())
        print("sum", *rows.sum(axis=0), rows.sum())
    if args.check:
        check(data)
