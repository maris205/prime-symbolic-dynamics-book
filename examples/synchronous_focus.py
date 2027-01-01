"""Finite checks for synchronous focusing, §§12.325–335. Python 3.10+, NumPy."""
from functools import lru_cache
from math import gcd, pi, prod, sqrt
import numpy as np


def e(x):
    return np.exp(2j*pi*x)


@lru_cache(maxsize=1)
def primes():
    # One-based prime indices. Keep only odd numbers during sieving.
    odd = np.ones(40_000_000, bool)
    odd[0] = False
    for p in range(3, int(sqrt(2*len(odd)))+1, 2):
        if odd[p//2]:
            odd[p*p//2::p] = False
    return np.r_[0, 2, 2*np.flatnonzero(odd)+1]


def schedule(power):
    """Sweep actual t boundaries. Only the last division uses binary64."""
    r, H = 2**power, power**2
    P = primes()
    counts = np.zeros(H, int)
    previous, iterations, switches, largest_shift = 1., [], 0, 0
    events = [(2., 0, 0)]
    last = -2
    for j, i in enumerate(range(H, 2*H)):
        h, steps = 0, 0
        while True:
            m = r+h
            assert m < len(P) and m >= i
            K = prod(map(int, P[m-i+1:m+1]))
            nxt = K.bit_length()-1
            steps += 1
            if nxt == h:
                break
            assert nxt > h and steps < 200
            h = nxt
        assert last+2 <= h and 2**h <= K < 2**(h+1)
        iterations.append(steps)
        largest_shift = max(largest_shift, abs(h-((int(P[r])**i).bit_length()-1)))
        last = h
        # Both adjacent layers use K. The switch is at u*K/2**h = 2.
        switches += 5*K*K < (16 << (2*h)) < 10*K*K
        for offset in (h, h+1):
            lower = (4 << (2*offset))/(5*K*K)
            lo, hi = max(1., lower), min(2., 4*lower)
            if lo < hi:
                events.extend([(lo, j, 1), (hi, j, -1)])
    all_one = sq = mean = 0.
    for time, j, change in sorted(events):
        length = time-previous
        mean += length*counts.sum()
        sq += length*(counts.sum()/H-1)**2
        if np.all(counts == 1):
            all_one += length
        counts[j] += change
        previous = time
    assert not counts.any() and 0 <= all_one <= 1+1.e-12
    assert abs(all_one-1) < 1.e-12 and abs(mean-H) < 1.e-10 and sq == 0
    return H, switches, max(iterations), largest_shift, sqrt(sq)


def scrambled(m, rng):
    """One point per binary stratum. Independent uniform tails below depth."""
    indices = np.arange(m)
    y = np.zeros(m)
    for bit in range(m.bit_length()):
        flips = rng.integers(0, 2, 1 << bit)
        y += (((indices >> bit) & 1) ^ flips[indices % (1 << bit)]) / (2 << bit)
    y += rng.random(m)/(1 << m.bit_length())
    for j in range(m.bit_length()):
        b = 1 << j
        blocks = (b*y[:m//b*b]).astype(int).reshape(-1, b)
        assert np.all(np.sort(blocks, axis=1) == np.arange(b))
    return y


def active(K, H, rng):
    m, F = round(pi*K/(2*H)), K//H**2
    s = (np.arange(1, m+1)*K-1)//m
    assert np.all((s+1)*m//K-s*m//K == 1) and F > 0
    x = (s+.5)/K
    eta = .5*(np.cos(2*pi*x) < 0)
    phi = (np.floor(scrambled(m, rng)*F)+eta)/K
    return x, eta, phi


def bundle(H):
    """Directly sum H small tables. This check omits the moving address gates."""
    rng = np.random.default_rng(12615+H)
    P = primes()
    start = np.searchsorted(P, 8191)
    modes = np.array([[-1., 1.], [-1., 1.]], complex)
    energy = 0.
    for p in P[start:start+H]:
        K = int(p)
        x, eta, phi = active(K, H, rng)
        for row, sign in enumerate((1, -1)):
            for n in (1, 2):
                val = e(n*(sign*K*phi-x)).sum()/K
                ref = e(n*(sign*eta-x)).sum()/K
                assert abs(val-ref) < 2.e-12
                modes[row, n-1] += val
            offsets = np.arange(H**2//4+1)[:, None]
            z = e(sign*(eta+offsets*phi)-x).sum(axis=1)/K
            energy += ((1+offsets.ravel()/K)**(-1.5)*abs(z)**2).sum()/4
    assert np.max(abs(modes[0]-modes[1])) < 2.e-11
    return abs(modes[0, 0]), abs(modes[0, 1]-1), energy


def mask_checks():
    # x=(s+1/2)/a. Compare complete negative parts with both majorants.
    cases, err = 0, 0.
    D, W, J0 = 8, 11, 73
    n = np.arange(1, D)
    J = np.arange(J0-W+1, J0+W)
    weights = (1-abs(J-J0)/W)/W
    M = 10007
    for b, c in ((1, 1), (2, 1), (3, 2), (5, 3), (11, 1), (77, 1), (73, 2)):
        x = (np.arange(M)+.5)*c/(b*M)
        total, upper = np.zeros(M, complex), np.zeros(M)
        hits = np.zeros(len(J), bool)
        for l in n[n % c == 0]:
            step = b//gcd(b, int(l))
            y = l*(.5-x)
            valid = J % step == 0
            hits |= valid
            direct = weights[valid] @ e(J[valid, None]*y)
            z = (y+np.arange(step)[:, None]/step+.5) % 1 - .5
            terms = (np.sinc(W*z)/np.sinc(z))**2
            ref = (terms*e(J0*z)).mean(axis=0)
            err = max(err, np.max(abs(direct-ref)))
            total += 2*(1-l/D)*direct*e(.137*l)
            upper += 2*terms.mean(axis=0)
        cap = weights @ hits
        assert cap > 0 and min(total.real) >= -cap-1.e-10
        degree = max(1, int(np.ceil(upper.max()/cap)))
        G = 2*cap*(1-(1-upper/(degree*cap))**degree)
        assert min(G+total.real) >= -1.e-10 and max(G) <= 2*cap+1.e-10
        assert np.all(G <= 2*upper+1.e-10)
        assert degree*D*W*c/(b*M) < .5
        cases += 1
    assert err < 2.e-11
    return cases, err


POWERS = (12, 14, 16, 18, 20, 22)
SIZES = (4, 8, 16, 32, 64)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Checks require assertions enabled.")
    print("Clipped masks, maximum identity error:", mask_checks())
    print("power, H, switches, max steps, max shift vs proxy, RMS count discrepancy")
    for power in POWERS:
        print(power, *schedule(power))
    print("H, first residual, second deviation, unmerged near-order energy")
    for H in SIZES:
        print(H, *bundle(H))
