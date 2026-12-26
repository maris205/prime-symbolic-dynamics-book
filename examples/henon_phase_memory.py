"""Nested binary phases on folded equal-speed groups, alpha=1/3, nu=1.

The phase expectation is analytic. Height averages use midpoint quadrature.
Run with Python >=3.10, NumPy and assertions enabled.
"""
from fractions import Fraction
from math import log, sqrt

import numpy as np

if __package__:
    from .henon_scale_merge import groups
else:
    from henon_scale_merge import groups


def levels(z):
    """Mean variance by depth, including the residual after log2(N) bits.

    Each row of z is one height in a complete block of N groups. Computing
    every cross pair separately would take quadratic time. In each 2D panel
    bin the signed tent values by angular cell on each side and contract
    the two sums. Total work is O(N log N) per height.
    """
    z = np.atleast_2d(np.asarray(z, dtype=np.float64))
    samples, n = z.shape
    assert n > 0 and n & (n-1) == 0 and samples > 0
    base = np.floor(z)
    signs = 1 - 2*(base.astype(np.int64) & 1)
    r = z-base
    x = np.where(signs > 0, r, 1-r)
    out = []
    D = 1
    while D < n:
        cell = x.astype(np.int64)
        t = x-cell
        a = signs*np.minimum(t, 1-t)
        if D == 1:
            out.append(np.square(a[:, ::2]-a[:, 1::2]).sum()/samples)
        else:
            # x=D is a zero of the tent, so it can use the last cell.
            idx = np.minimum(cell, D-1).reshape(-1, D)
            idx += (D*np.arange(len(idx)))[:, None]
            sums = np.bincount(idx.ravel(), a.ravel(), minlength=a.size)
            cross = sums.reshape(-1, 2, D).prod(axis=1).sum()
            diag = np.square(a).sum()
            value = (diag-2*cross/D)/(D*samples)
            assert value >= -1e-12*(1+diag/(D*samples))
            out.append(max(value, 0.0))
        x *= 2
        D *= 2
    t = x-np.floor(x)
    out.append((t*(1-t)).mean())
    return np.array(out)


def windows(powers=range(10, 21, 2), samples=128):
    """Map log2(R) to window diagnostics. Block keys are B, not M."""
    powers = tuple(powers)
    assert min(powers) >= 1 and samples >= 1
    result = {}
    for p in powers:
        R = 1 << p
        y = R*(1+(np.arange(samples)+0.5)/samples)
        bias = -y*(np.log(y)+np.euler_gamma+log(2)-1)
        ind = 0.
        blocks = {}
        for M, L, inv in groups(Fraction(1, 3), 2*R):
            if y[-1]*inv[0] <= 1:
                continue
            spectrum = np.zeros(len(inv).bit_length())
            batch = max(1, (1 << 17)//len(inv))
            for k in range(0, samples, batch):
                sl = slice(k, k+batch)
                u = y[sl, None]*inv
                z = (2*L)*np.sqrt(np.maximum((u-1)*(u+1), 0.))
                bias[sl] += z.sum(axis=1)
                t = z-np.floor(z)
                ind += (t*(1-t)).sum()/samples
                spectrum += levels(z)*(len(z)/samples)
            blocks[2*M] = spectrum
        result[p] = dict(ind=float(ind), tree=float(sum(v.sum() for v in blocks.values())),
                         bias2=float(np.mean(bias**2)), blocks=blocks)
    return result


def check_affine():
    """All effective masks on B=8 and 32, with four angle bits.

    At depth d the address is B*D + payload. The constant bit XOR the bit
    at B*D gives one independent intercept per block. Both blocks share the
    same low coefficients. The payload needs 2,2,2,3 bits at d=0,1,2,3.
    """
    widths = (2, 2, 2, 3)
    states = np.arange(1 << sum(w+2 for w in widths), dtype=np.int32)
    parity = np.array([k.bit_count() & 1 for k in range(8)], dtype=np.int32)
    codes = []
    for block, n in enumerate((4, 8)):
        i = np.arange(n, dtype=np.int32)
        p = np.zeros((len(states), n), dtype=np.int32)
        shift = 0
        for d, width in enumerate(widths):
            D = 1 << d
            intercept = (states >> (shift+block)) & 1
            mask = (states >> (shift+2)) & ((1 << width)-1)
            payload = D*(i//(2*D))+p
            bit = intercept[:, None] ^ parity[payload & mask[:, None]] ^ ((i//D) & 1)
            p = 2*p+bit
            shift += width+2
            if 2*D <= n:
                assert np.all(np.sort(p.reshape(-1, 2*D), axis=1) == np.arange(2*D))
        for col in p.T:
            assert np.array_equal(np.bincount(col), np.full(16, len(states)//16))
        codes.append(p)
    for u in codes[0].T:
        for v in codes[1].T:
            assert np.array_equal(np.bincount(16*u+v), np.full(256, len(states)//256))

    # z=t/16. Midpoints w=(2p+1)/32 give exact counts on whole cells.
    # Use integer sums of squares, including conditional expectations
    # multiplied by 16. All values passed to levels are dyadic rationals.
    for nums in ([5, 7, 14, 21, 41, 9, 0, 28, 31, 34, 47, 48], [19]*12):
        total = np.zeros(len(states), dtype=np.int64)
        for offset, p in zip((0, 4), codes):
            n = p.shape[1]
            t = np.array(nums[offset:offset+n])
            g = sum(np.abs(64*l+2*np.arange(16)+1) <= 2*t[:, None] for l in range(-3, 4))
            assert np.array_equal(g.sum(axis=1), t)
            actual = 16*g[np.arange(n), p].sum(axis=1)
            prev = t.sum()
            expected = levels(t/16)
            for d, value in enumerate(expected):
                D = 2 << d
                if D <= n:
                    means = D*g.reshape(n, D, -1).sum(axis=2)
                    cur = means[np.arange(n), p//(16//D)].sum(axis=1)
                else:
                    cur = actual
                assert np.square(cur-prev).sum() == value*256*len(states)
                prev = cur
            centered = actual-t.sum()
            assert centered.sum() == 0 and (centered*total).sum() == 0
            assert np.square(centered).sum() == expected.sum()*256*len(states)
            total += centered


def check_quadratic():
    """Independent direct integration of cells and explicit cross pairs."""
    rng = np.random.default_rng(4107)
    for n in (1, 2, 4, 8, 16, 32):
        z = rng.uniform(0, 8, size=(13, n))
        z[0] = np.arange(n)
        z[1] = 2.3
        f = z[:, :, None] % 1
        odd = (np.floor(z[:, :, None]).astype(int) & 1) == 1
        values = []
        D = 1
        while D <= n:
            w = np.arange(2*D+1)/(2*D)
            integral = np.where(odd, np.maximum(w+f-1, 0), np.minimum(w, f))
            if D == n:
                u = D*np.diff(integral[:, :, ::2], axis=2)
                values.append((u*(1-u)).sum(axis=(1, 2)).mean()/D)
                break
            a = -D*np.diff(integral, n=2, axis=2)[:, :, ::2]
            v = 0.
            for start in range(0, n, 2*D):
                for i in range(start, start+D):
                    for j in range(start+D, start+2*D):
                        v += np.square(a[:, i]-a[:, j]).sum()
            values.append(v/(len(z)*D*D))
            D *= 2
        np.testing.assert_allclose(levels(z), values, atol=2e-14, rtol=2e-14)


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=int, default=257,
                        help="midpoints per window (odd counts avoid dyadic alignment)")
    parser.add_argument("--powers", type=int, nargs="+", default=range(10, 21, 2),
                        help="exponents p of the window starts R=2^p")
    args = parser.parse_args()
    check_affine()
    check_quadratic()
    print("Affine masks, dyadic levels, cross-block pairs and direct integrals passed.")
    print(f"{args.samples} midpoints per window")
    print("R independent tree bias2 cancelled_fraction rms_over_R_quarter")
    for p, row in windows(args.powers, args.samples).items():
        R = 1 << p
        v, t, b = row["ind"], row["tree"], row["bias2"]
        print(R, *(f"{x:.10g}" for x in (v, t, b, 1-t/v, sqrt((t+b)/sqrt(R)))))
