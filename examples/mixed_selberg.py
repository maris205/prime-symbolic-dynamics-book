"""Exact Selberg masks on the mixed winding grids (Python 3.10+).

The losses concern the common-envelope divisor masks. They do not include
the Fourier envelope, phase rounding or the rest of the counting spectrum.
"""
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, lcm


@lru_cache(None)
def _sieve(B):
    mu = [1] * (B + 1)
    phi = list(range(B + 1))
    for p in range(2, B + 1):
        if phi[p] != p:
            continue
        for j in range(p, B + 1, p):
            mu[j] *= -1
            phi[j] -= phi[j] // p
        for j in range(p * p, B + 1, p * p):
            mu[j] = 0
    return tuple(mu), tuple(phi)


def weights(B: int, n: int = 1) -> dict[int, Fraction]:
    """Return the optimal weights for squarefree C <= B coprime to n."""
    if B < 1 or n < 1:
        raise ValueError("B and n must be positive")
    mu, phi = _sieve(B)
    support = [c for c in range(1, B + 1) if mu[c] and gcd(c, n) == 1]
    inv_phi = {c: Fraction(1, phi[c]) for c in support}
    G = sum(inv_phi.values())
    out = {}
    for c in support:
        inner = sum(inv_phi[u] for u in range(1, B // c + 1)
                    if u in inv_phi and gcd(u, c) == 1)
        out[c] = mu[c] * c * inv_phi[c] * inner / G
    return out


def _integers(w):
    """Use a common denominator to avoid gcd reductions inside double sums."""
    den = lcm(*(v.denominator for v in w.values()))
    return {d: v.numerator * (den // v.denominator) for d, v in w.items()}, den


def loss(weights: dict[int, Fraction]) -> Fraction:
    """Exact LCM mean square, including both orders of each off-diagonal pair."""
    coeff, den = _integers(weights)
    period = lcm(*coeff)
    rows = list(coeff.items())
    total = 0
    for i, (c, x) in enumerate(rows):
        total += x * x * (period // c)
        total += 2 * x * sum(y * (period // lcm(c, d)) for d, y in rows[:i])
    return Fraction(total, den * den * period)


def check_inverse(B, n, w):
    """Check the forward transform, its Möbius inverse and the optimum."""
    mu, phi = _sieve(B)
    assert set(w) == {c for c in range(1, B + 1) if mu[c] and gcd(c, n) == 1}
    assert w[1] == 1 and all(abs(v) <= 1 for v in w.values())
    G = sum(Fraction(1, phi[c]) for c in w)
    x = {e: sum(w[c] / c for c in range(e, B + 1, e) if c in w) for e in w}
    for e in w:
        assert x[e] == Fraction(mu[e], phi[e]) / G
        assert w[e] == e * sum(mu[c // e] * x[c]
                               for c in range(e, B + 1, e) if c in w)
    assert sum(phi[e] * x[e]**2 for e in x) == 1 / G == loss(w)
    return 1 / G


def demo(B: int) -> tuple[Fraction, Fraction]:
    """First-harmonic losses before and after deleting C=6 without refitting."""
    if B < 6:
        raise ValueError("The deletion test requires B >= 6")
    w = weights(B)
    optimum = check_inverse(B, 1, w)
    removed = w.pop(6)
    deleted = loss(w)
    assert deleted == optimum + removed**2 / 6 > optimum
    assert loss({1: w[1]}) == 1 > optimum
    return optimum, deleted


@lru_cache(maxsize=128)
def _general_transform(B, n):
    """Ramanujan coefficients and the normalized diagonal optimizer."""
    if B < 1 or n < 1:
        raise ValueError("B and n must be positive")
    mu, phi = _sieve(B)
    ram = [0] * (B + 1)
    for j in range(1, B + 1):
        if n % j == 0:
            for e in range(j, B + 1, j):
                ram[e] += j * mu[e // j]
    G = sum(Fraction(ram[e]**2, phi[e]) for e in range(1, B + 1))
    x = (Fraction(0),) + tuple(Fraction(ram[e], phi[e]) / G
                               for e in range(1, B + 1))
    return tuple(ram), x, 1 / G


def general_weights(B: int, n: int) -> dict[int, Fraction]:
    """All C <= B, including zero weights, under sum_{C | n} w_C = 1."""
    _, x, _ = _general_transform(B, n)
    mu, _ = _sieve(B)
    return {c: c * sum(mu[k] * x[c * k] for k in range(1, B // c + 1))
            for c in range(1, B + 1)}


def general_loss(B: int, n: int) -> Fraction:
    """Optimal LCM mean square over all denominators with centre n."""
    return _general_transform(B, n)[2]


def check_general(B, n):
    """Verify the inverse transform and the gain over the coprime support."""
    w = general_weights(B, n)
    ram, x, optimum = _general_transform(B, n)
    mu, phi = _sieve(B)
    assert set(w) == set(range(1, B + 1))
    assert max(abs(t) for t in w.values()) <= B
    assert sum(w[c] for c in w if n % c == 0) == 1
    assert sum(ram[e] * x[e] for e in w) == 1
    for e in w:
        assert x[e] == sum(w[c] / c for c in range(e, B + 1, e))
        assert ram[e] == sum(j * mu[e // j] for j in range(1, e + 1)
                             if gcd(e, n) % j == 0)
    assert loss(w) == sum(phi[e] * x[e]**2 for e in w) == optimum
    old = weights(B, n)
    gap = loss(old) - optimum
    assert gap == loss({c: old.get(c, 0) - w[c] for c in w}) >= 0
    if n == 1:
        assert all(w[c] == old.get(c, 0) for c in w)
        assert gap == 0
    return w, optimum, gap


def packet_loss(weights: dict[int, Fraction], K: int, W: int) -> Fraction:
    """Exact mean over the finite packet 0 < |offset| <= W at base K."""
    if W < 1:
        raise ValueError("W must be positive")
    coeff, den = _integers(weights)
    packet = [0] * (2 * W + 1)
    for c, x in coeff.items():
        for j in range((W - K) % c, len(packet), c):
            packet[j] += x
    packet[W] = 0
    return Fraction(sum(x * x for x in packet), 2 * W * den * den)


def check_packet(w, K, W):
    """Compare actual offsets with exact interval counts for every pair."""
    actual = packet_loss(w, K, W)
    coeff, den = _integers(w)
    total = 0
    for c, x in coeff.items():
        for d, y in coeff.items():
            m = lcm(c, d)
            count = (K + W) // m - (K - W - 1) // m - int(K % m == 0)
            total += x * y * count
    assert actual == Fraction(total, 2 * W * den * den)
    assert abs(actual - loss(w)) <= sum(abs(v) for v in w.values())**2 / W
    return actual


def grid_checks(B=10, W=12):
    """Check the lifted address, root mask and old-grid zeros with integers.

    Probe every intermediate period as well as the three transmitting bases,
    so that an address can hit while the root-of-unity average vanishes.
    """
    primes = []
    p = max(B * W, 64) + 1
    while len(primes) < 3 * B:
        if all(p % t for t in range(2, isqrt(p) + 1)):
            primes.append(p)
        p += 1
    grids = [1]
    for p in reversed(primes):
        grids.append(grids[-1] * p)
    counts = [0, 0, 0, 0]  # tested, integer addresses, lift zeros, old-grid zeros
    for n in range(1, B + 1):
        w = weights(B, n)
        check_inverse(B, n, w)
        for i in range(1, 3 * B, B):
            K = grids[i]
            F = grids[i-1] * ((K // grids[i-1]) // 32)
            check_packet(w, K, W)
            for c in w:
                H = grids[i+c-1]
                assert gcd(c, H) == 1
                for j, source in enumerate(grids[1:], 1):
                    for offset in range(-W, W + 1):
                        v = n * (source + offset)
                        hit = (H * v) % (c * source) == 0
                        inherited = (K * v) % source == 0
                        mask = hit and inherited
                        assert mask == ((K * v) % (c * source) == 0)
                        zero = v % source != 0 and (F * v) % source == 0
                        if offset == 0:
                            assert mask == (c == 1)
                        else:
                            assert (mask and not zero) == (
                                j == i and (K + offset) % c == 0)
                        counts[0] += 1
                        counts[1] += hit
                        counts[2] += hit and not inherited
                        counts[3] += mask and zero
    assert min(counts) > 0
    return tuple(counts)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Checks require assertions enabled.")
    print("Grid tests, hits, lift zeros, old-grid zeros:", *grid_checks())
    print("   B    optimal       delete-6      only-1      packet optimal")
    for B in (6, 10, 20, 40, 80, 160, 320, 640):
        optimum, deleted = demo(B)
        packet = check_packet(weights(B), K=10**30 + 57, W=100_000)
        print(f"{B:4d}    {float(optimum):.9f}   {float(deleted):.9f}"
              f"   1           {float(packet):.9f}")
    # Here the packet is n + offset/K, so the mask argument is n*K + offset.
    # It is different from n*(K + offset) when n and C have a common factor.
    K = 1009
    for B in (1, 6, 10, 20, 40, 80):
        for n in range(1, 13):
            w, optimum, gap = check_general(B, n)
            assert sum(w[c] for c in w if n * K % c == 0) == 1
            check_packet(w, n * K, W=300)
    print("General checks passed. At n=1 the extra weights vanish exactly.")
    w, optimum, gap = check_general(6, 2)
    print("B=6, n=2:", ", ".join(f"w[{c}]={x}" for c, x in w.items()))
    print("All denominators, coprime support, gain:", optimum, optimum + gap, gap)
