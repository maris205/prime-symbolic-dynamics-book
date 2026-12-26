"""Pair two adjacent speed blocks with equal group counts, alpha=1/5.

At each eligible depth one common Bernoulli switch complements all the
right block's address signs relative to the left. Switches are independent
across depths. Phase integration is analytic, heights use midpoint quadrature.
Run with Python >=3.10, NumPy and assertions enabled.
"""
from fractions import Fraction

import numpy as np

if __package__:
    from .henon_phase_memory import levels
    from .henon_scale_merge import groups
else:
    from henon_phase_memory import levels
    from henon_scale_merge import groups


def _tents(z, D):
    """Cell and signed coefficient, with all heights and panels stacked."""
    base = np.floor(z)
    even = (base.astype(np.int64) & 1) == 0
    r = z-base
    x = D*np.where(even, r, 1-r)
    cell = x.astype(np.int64)
    t = x-cell
    a = np.where(even, 1., -1.)*np.minimum(t, 1-t)
    return cell.reshape(-1, 2*D), a.reshape(-1, 2*D)


def _products(left, right, D):
    """Sum the matrix of tent inner products over heights and 2D panels."""
    i, a = _tents(left, D)
    j, b = _tents(right, D)
    return ((i[:, :, None] == j[:, None, :])*a[:, :, None]*b[:, None, :]).sum(axis=0)


def _kernel(K, lam):
    """Return the multiplier of the tent products and the next prefix kernel."""
    size = len(K)
    D = size//2
    tau = np.where(np.arange(size) < D, 1, -1)
    correction = -lam*K*np.outer(tau, tau)
    # Across two separate previous panels all prefix pairs were independent.
    new = np.ones((2*size, 2*size))
    new[:size, :size] = new[size:, size:] = K+correction
    return correction/(D*D), new


def covariance(products, lam):
    """Signed contributions, one per eligible depth. No factor of two."""
    assert 0 <= lam <= 1
    K = np.ones((2, 2))
    out = []
    for matrix in products:
        assert matrix.shape == K.shape
        weights, K = _kernel(K, lam)
        out.append((matrix*weights).sum())
    return np.array(out)


def windows(B=1 << 15, powers=None, samples=257, lambdas=(.25, .5, 1.)):
    """Return pair diagnostics indexed by log2(R). No other blocks included."""
    assert B >= 32 and B & (B-1) == 0 and (B.bit_length()-1) % 5 == 0
    assert samples > 0
    (_, L, u), (_, L2, v) = [(M, L, inv) for M, L, inv in groups(Fraction(1, 5), 4*B-1)
                              if 2*M in (B, 2*B)]
    n = len(u)
    assert L2 == 2*L and len(v) == n
    q = n.bit_length()-1
    eligible = [1 << d for d in range(q) if (1 << (3*d))*B*B <= n**3]
    assert eligible
    if powers is None:
        powers = range(2*q-4, 2*q+5)
    out = {}
    for p in powers:
        y = (1 << p)*(1+(np.arange(samples)+.5)/samples)
        products = [np.zeros((2*D, 2*D)) for D in eligible]
        marginal = np.zeros(2)
        batch = max(1, (1 << 17)//n)
        for start in range(0, samples, batch):
            yy = y[start:start+batch, None]
            z = []
            for j, (h, inv) in enumerate(((2*L, u), (2*L2, v))):
                x = yy*inv
                a = h*np.sqrt(np.maximum((x-1)*(x+1), 0.))
                z.append(a)
                marginal[j] += levels(a).sum()*len(yy)/samples
            for D, matrix in zip(eligible, products):
                matrix += _products(z[0], z[1], D)/samples
        base = float(marginal.sum())
        cov = {lam: covariance(products, lam) for lam in lambdas}
        joint = {lam: base+2*values.sum() for lam, values in cov.items()}
        for values in cov.values():
            assert values.sum()**2 <= marginal.prod()+1e-9
        out[p] = dict(left=marginal[0], right=marginal[1], base=base, cov=cov, joint=joint)
    return out


def _codes():
    """Synthetic pair N=4, shared depths D=1,2, then unshared D=4."""
    # Two intercepts and one shared low mask bit at each of D=1,2.
    # At D=4 there are two low bits. The high two state bits are switches.
    state = np.arange(1 << 12, dtype=np.int64)[:, None]
    codes = np.zeros((2, len(state), 4), dtype=np.int64)
    i = np.arange(4)
    parity = np.array([0, 1, 1, 0])
    switches = state >> 10
    for d, shift in enumerate((0, 3, 6)):
        D = 1 << d
        mask = (state >> (shift+2)) & (3 if d == 2 else 1)
        for b in (0, 1):
            intercept = (state >> (shift+b)) & 1
            if b and d < 2:
                active = ((switches >> d) & 1) == 1
                intercept = np.where(active, 1-((state >> shift) & 1), intercept)
            payload = D*(i//(2*D))+codes[b]
            bit = intercept ^ parity[payload & mask] ^ ((i//D) & 1)
            codes[b] = 2*codes[b]+bit
    return codes, np.array([0, 1, 1, 2])[switches.ravel()]


def check_pair():
    """Exhaust the 4096 mask/switch states with exact dyadic weights."""
    codes, active = _codes()
    # Each threshold is t/8. The whole count is constant within each cell.
    t = np.array([[5, 7, 14, 21], [4, 13, 27, 11]])
    products = [_products(t[0]/8, t[1]/8, D) for D in (1, 2)]
    g = sum(np.abs(32*l+2*np.arange(8)+1) <= 2*t[:, :, None] for l in range(-3, 4))
    assert np.array_equal(g.sum(axis=2), t)
    # traces[d] is eight times the conditional expectation at depth d.
    traces = []
    for D in (1, 2, 4, 8):
        table = D*g.reshape(2, 4, D, -1).sum(axis=3)
        traces.append(table[np.arange(2)[:, None, None], np.arange(4),
                            codes//(8//D)].sum(axis=2))
    for num in (0, 1, 2, 4):
        lam = num/4
        weights = num**active*(4-num)**(2-active)
        mass = weights.sum()
        assert mass == 1024*16
        K = np.ones((2, 2))
        for D in (1, 2, 4):
            # D^2 times the probability of any specified common prefix.
            full = np.ones((4, 4))
            for i in range(0, 4, 2*D):
                width = min(4, 2*D)
                full[i:i+width, i:i+width] = K[:width, :width]
            p, q = codes//(8//D)
            for k in range(D):
                shared = (p == k).T @ (weights[:, None]*(q == k))
                assert np.array_equal(D**2*shared, mass*full)
            _, K = _kernel(K, lam)
        pred = covariance(products, lam)
        for delta, value in zip(np.diff(traces, axis=0), [*pred, 0.]):
            assert (weights*delta[0]*delta[1]).sum() == 64*mass*value
        a, b = traces[-1]-traces[0]
        for j, f in enumerate((a, b)):
            assert (weights*f).sum() == 0
            assert (weights*f*f).sum() == 64*mass*levels(t[j]/8).sum()
        assert (weights*a*b).sum() == 64*mass*pred.sum()


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--logB", type=int, default=15, help="log2(B), a multiple of five")
    parser.add_argument("--samples", type=int, default=257)
    parser.add_argument("--powers", type=int, nargs="+", help="values of log2(R)")
    args = parser.parse_args()
    check_pair()
    print("Prefix kernels, increments, marginals and total covariance passed.")
    print(f"B={1 << args.logB}, {args.samples} midpoints per window")
    print("log2_R lambda left right base covariance joint saved_fraction covariances_by_depth")
    for p, row in windows(1 << args.logB, args.powers, args.samples).items():
        for lam, values in row["cov"].items():
            joint = row["joint"][lam]
            data = (row["left"], row["right"], row["base"], values.sum(),
                    joint, 1-joint/row["base"] if row["base"] else 0., *values)
            print(p, lam, *(f"{x:.10g}" for x in data))
