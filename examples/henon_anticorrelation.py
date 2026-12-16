"""§11.20. Prime-controlled dyadic angles and exact finite variances.

Run with Python 3.10+ and NumPy. The natural origin is a single assignment.
The variance experiment averages over all fair independent exchanges instead.
Both use the K=0, nu=1 reference spectrum from §11.19.
"""
from fractions import Fraction
from itertools import product
from math import comb, isqrt

import numpy as np

from henon_deterministic import reference


M = 8
X = np.arange(1, M**4 + 1, dtype=np.int64)
LEVELS = (2, 4, 8)


def omega(z):
    """Number of distinct prime divisors."""
    count, p = 0, 2
    while p*p <= z:
        if z % p == 0:
            count += 1
            while z % p == 0:
                z //= p
        p += 1
    return count + (z > 1)


def primes_after(limit, count):
    """The first count primes strictly above limit, by segmented sieving."""
    start, primes = limit+1, []
    while len(primes) < count:
        end = start + 32768
        segment = bytearray([1]) * (end-start)
        bound = isqrt(end-1)
        base = bytearray([1]) * (bound+1)
        for p in range(2, bound+1):
            if base[p]:
                for k in range(p*p, bound+1, p):
                    base[k] = 0
                first = max(p*p, (start+p-1)//p * p)
                for k in range(first, end, p):
                    segment[k-start] = 0
        primes.extend(start+i for i, keep in enumerate(segment) if keep)
        start = end
    return primes[:count]


def refine(cells, D, switches, eta):
    """Refine in increasing position-block and parent-cell order."""
    m, d = len(cells), D//2
    children = np.full(m, -1, dtype=np.int64)
    assert len(switches) == m//2
    for start in range(0, m, D):
        for a in range(d):
            pair = [i for i in range(start, start+D) if cells[i] == a]
            assert len(pair) == 2 and pair[0] < start+d <= pair[1]
            i, j = sorted(pair, key=lambda n: (-eta[n], n))
            bit = switches[start//2+a]
            children[i], children[j] = 2*a+bit, 2*a+1-bit
    assert np.array_equal(children//2, cells)
    assert np.all(np.sort(children.reshape(-1, D), axis=1) == np.arange(D))
    return children


def origin_blocks(max_m=128):
    """Ranks with and without eta ordering, using the same prime pairs."""
    blocks = {1: (np.array([0]), np.array([0]))}  # beta_1 = 1/2
    last = 0
    for j in range(1, max_m.bit_length()):
        m = 2**j
        eta = [sum(comb(omega(4*n+e), 2) for e in (-1, 1)) for n in range(m, 2*m)]
        primes = primes_after(max(8*m+1, m**4, last), j*m)
        last = primes[-1]
        # For odd p,r, ((pr-1)//2) mod 2 is the second-lowest bit of pr.
        bits = [(p % 4 * (r % 4) % 4)//2 for p, r in zip(primes[::2], primes[1::2])]
        cells = plain = np.zeros(m, dtype=np.int64)
        for level in range(j):
            switches = bits[level*(m//2):(level+1)*(m//2)]
            cells = refine(cells, 2**(level+1), switches, eta)
            plain = refine(plain, 2**(level+1), switches, [0]*m)
        blocks[m] = cells, plain
        print(f"M={m:3} primes={primes[0]}..{last} ones={sum(bits)}/{len(bits)}"
              f" changed ranks={np.count_nonzero(cells != plain)}")
        if m <= 16:
            print(f"  eta={eta}\n  swaps={bits}\n  ranks={cells.tolist()}"
                  f"\n  n-order={plain.tolist()}")
    return blocks


def origin_counts(blocks):
    """Include all rows for X <= 2*max(blocks), where omitted rows are inactive."""
    x = np.array([16, 32, 64, 128, 256], dtype=np.int64)
    assert x[-1] <= 2*max(blocks)
    counts = np.zeros((2, len(x)), dtype=np.int64)
    for m, pair in blocks.items():
        k, bits = reference(m, np.arange(m, 2*m), x)
        for run, ranks in enumerate(pair):
            counts[run] += (k//m).sum(axis=1) + bits[:, np.arange(m), ranks].sum(axis=1)
    print(f"X={x.tolist()} full reference totals")
    print(f"  origin={counts[0].tolist()}  n-order={counts[1].tolist()}")

    m = 16
    k, bits = reference(m, np.arange(m, 2*m), X)
    local = [(k//m).sum(axis=1) + bits[:, np.arange(m), ranks].sum(axis=1)
             for ranks in blocks[m]]
    diff = local[0] - local[1]
    peak = np.argmax(abs(diff))
    print(f"M=16: different counts at {np.count_nonzero(diff)}/{len(X)} thresholds,"
          f" max change={abs(diff[peak])} first at X={X[peak]}"
          f" (origin={local[0][peak]}, n-order={local[1][peak]})")


def histories():
    """Each parent state has 2^(M/2) ordered continuations, all equiprobable."""
    choices = list(product((0, 1), repeat=M//2))
    states = [np.zeros((1, M), dtype=np.int64)]
    for D in LEVELS:
        following = np.array([refine(cells, D, bits, [0]*M)
                              for cells in states[-1] for bits in choices])
        assert len(np.unique(following, axis=0)) == len(following)
        for col in following.T:
            assert np.all(np.bincount(col) == len(following)//D)
        states.append(following)
    assert states[-1].shape == (4096, M)
    return states


def layer_formula(bits, D):
    """M² times the two layer variances, using all cross-half pairs i,j."""
    m, d = bits.shape[1], D//2
    sums = bits.reshape(len(bits), m, D, m//D).sum(axis=-1)
    # delta[n,a] = M*h[n,a]/d, so no division is needed.
    delta = sums[:, :, ::2] - sums[:, :, 1::2]
    exchange = np.zeros(len(bits), dtype=np.int64)
    independent = np.zeros_like(exchange)
    for start in range(0, m, D):
        for i in range(start, start+d):
            for j in range(start+d, start+D):
                u, v = delta[:, i], delta[:, j]
                exchange += ((u-v)**2).sum(axis=1)
                independent += (u*u + v*v).sum(axis=1)
    return exchange, independent


def smooth_blocks():
    """Use only the layer formula on larger blocks, at X=4m."""
    for m in (8, 16, 32, 64, 128):
        k, bits = reference(m, np.arange(m, 2*m), np.array([4*m]))
        layers = [layer_formula(bits, 2**j) for j in range(1, m.bit_length())]
        a, b = np.array(layers).sum(axis=0).ravel()
        r = k % m
        assert b == (r*(m-r)).sum()
        print(f"M={m:3} X={4*m:3}  M^2*variance: exchange={a}, independent={b},"
              f" ratio={a/b:.6f}")


def check_tree(bits, states, variance):
    """Check every parent expectation and the second moments by enumeration."""
    initial = bits.sum(axis=(1, 2))[:, None]
    prev = initial
    for D, children, target in zip(LEVELS, states[1:], variance, strict=True):
        # M times the conditional mean, minus the same row constants throughout.
        means = D*bits.reshape(len(bits), M, D, M//D).sum(axis=-1)
        current = sum(means[:, n, col] for n, col in enumerate(children.T))
        branches = current.reshape(len(bits), prev.shape[1], -1)
        assert np.array_equal(branches.sum(axis=-1), branches.shape[-1]*prev)
        squared = ((branches-prev[:, :, None])**2).sum(axis=(1, 2))
        assert np.array_equal(squared, len(children)*target)
        prev = current
    assert np.array_equal(((prev-initial)**2).sum(axis=1),
                          len(states[-1])*variance.sum(axis=0))


def variance_experiment():
    """Return exact variance numerators, common denominator M² throughout."""
    states = histories()
    k, bits = reference(M, np.arange(M, 2*M), X)
    exchange, independent = np.array([layer_formula(bits, D) for D in LEVELS]).transpose(1, 0, 2)
    # Independent midpoints give independent Bernoulli remainders in each row.
    r = k % M
    assert np.array_equal(independent.sum(axis=0), (r*(M-r)).sum(axis=1))
    for start in range(0, len(X), 128):
        batch = slice(start, start+128)
        check_tree(bits[batch], states, exchange[:, batch])
    return exchange, independent


def report(exchange, independent):
    a, b = exchange.sum(axis=0), independent.sum(axis=0)
    print(f"M={M}, 4096 exchange assignments, 1 <= X <= {X[-1]}")
    print(f"  smaller={np.count_nonzero(a < b)} equal={np.count_nonzero(a == b)}"
          f" larger={np.count_nonzero(a > b)}")
    for label, values in [("exchange", a), ("independent", b)]:
        print(f"  mean variance ({label})={Fraction(int(values.sum()), M*M*len(X))}")
    print(f"variance numerators by D={LEVELS}, common denominator {M*M}")
    low, high = (a-b).argmin(), (a-b).argmax()
    # Here the two extremes of the difference also bound all defined ratios.
    assert b[low] > 0 and b[high] > 0
    assert np.all(a[low]*b <= a*b[low]) and np.all(a[high]*b >= a*b[high])
    for t in sorted({int(X[low]), int(X[high]), 32, 64, 128, 256}):
        i = t-1
        print(f"  X={t} exchange={exchange[:, i].tolist()} total={a[i]}"
              f" independent={independent[:, i].tolist()} total={b[i]}")
    _, bits = reference(M, np.arange(M, 2*M), X[[low, high]])
    h = bits[:, :, :M//2].sum(axis=2) - bits[:, :, M//2:].sum(axis=2)
    for t, row in zip(X[[low, high]], h, strict=True):
        print(f"  X={t} first layer M*h={row.tolist()}")


if __name__ == "__main__":
    origin_counts(origin_blocks())
    report(*variance_experiment())
    smooth_blocks()
