"""Enclose every candidate in the old windows by integer arithmetic (Python 3.10+).

For epsilon=1, t=0, c in {1,c_*}, certify the classification uniformly
over 0 <= B <= 1. The sieve uses NumPy for integer indices. No floating-point
test discards a row, a branch, or a harmonic. Run with assertions enabled.
"""
from fractions import Fraction
from math import isqrt, prod

from henon_origin import CENTRES, constant_bounds, factors, odd_primes


Q = 10**24  # fixed-point integer scale


def ceildiv(a, b):
    return -((-a)//b)


def grid(a, b):
    return int(a*Q), int(b*Q)+1  # nonnegative inputs


def calibrated():
    """Bracket a_* = c_*/pi^2 by testing both signs of the monotone equation."""
    m = 2**20
    # log 2 = 2 sum 3^(-2j-1)/(2j+1), geometric tail bound.
    h = sum(Fraction(2, (2*j+1)*3**(2*j+1)) for j in range(32))
    l, u = grid(h, h+Fraction(3, 3**65))
    harmonic = sum(Q//i for i in range(1, m+1))
    # H_m - log m - 1/(2m) is below gamma by at most 1/(12(m-1)^2).
    g = harmonic-20*u-Q//(2*m)
    G = harmonic+m-20*l-Q//(2*m)+ceildiv(Q, 12*(m-1)**2)
    assert Q % (2*m) == 0

    def equation(a):
        K = 200_001
        terms = sum(isqrt(Q**3//(k*k*Q+a))-Q//k for k in range(1, K+1, 2))
        # Tail of 2*(1/sqrt(k^2+a)-1/k) between -a/k^3 and
        # -a/k^3 + 3*a^2/(4*k^5), followed by integral comparison.
        lo = 2*g+l+2*terms-(K+1)-ceildiv(a, 4*K**2)
        hi = (2*G+u+2*terms+(K+1)-a//(4*(K+2)**2)
              +ceildiv(3*a*a, 16*Q*K**4))
        return lo, hi

    lo = 1_268_861_617_712 * (Q//10**11)
    hi = 1_268_861_617_715 * (Q//10**11)
    assert equation(lo)[0] > 0 and equation(hi)[1] < 0
    return lo, hi


def radius(k, a):
    return isqrt((k*Q)**2+a[0]*Q), isqrt((k*Q)**2+a[1]*Q)+1


def candidates(p, a):
    """None denotes all possible odd k in an early row."""
    x = p**3
    root = isqrt(x)
    rows = {d: None for d in range(1, root+1, 2)}
    for k in range(1, 2*root+4, 2):
        r, R = radius(k, a)
        # |s*r_k - X| <= 1 and d-1/4 <= s <= d+1+2/3.
        start = max(root+1, ceildiv(3*(x-1)*Q-5*R, 3*R))
        stop = (4*(x+1)*Q+r)//(4*r)
        for d in range(start | 1, stop+1, 2):
            rows.setdefault(d, []).append(k)
    return rows


def speed_table(ds, common):
    """Enclose miss products only at primes used by the selected rows."""
    limit = 2*max(ds)+3
    primes = odd_primes(limit)
    trial = primes[primes <= isqrt(limit)].tolist()
    all_hits, wanted = {}, set()
    for d in ds:
        first = tuple(factors(2*d+1, trial))
        hits = sorted(first+tuple(factors(2*d+3, trial)))
        all_hits[d] = first, hits
        wanted.update(hits)
    miss, value = {}, Q
    for i, q in enumerate(map(int, primes), start=1):
        value = value*(q-2)//q
        if q in wanted:
            miss[q] = (value, value+i)

    def corr(qs):
        return prod((Fraction(q-2, q-3) for q in qs if q > 3), start=Fraction(1))

    def amplitude(t, u):
        # v(1+v) = t/(4(1+t))*u, where t/Q represents the triple sum.
        return (isqrt(Q*Q+t*u*Q//(Q+t))-Q)//2

    speeds = {}
    for d, (first, hits) in all_hits.items():
        left, right, ratio = 0, 0, Fraction(1)
        for q in hits:
            lo, hi = miss[q]
            left += lo*ratio.numerator//ratio.denominator
            right += ceildiv(hi*ratio.numerator, ratio.denominator)
            ratio *= Fraction(2, q-2)
        both = tuple(factors(d, trial))+tuple(factors(d+1, trial))
        factor = Fraction(9, 8)*corr(both)*(int(3 in both)+corr(first))
        t, T = grid(common[0]*factor, common[1]*factor)
        v, V = amplitude(t, left), amplitude(T, right)+1
        e = d+1
        speeds[d] = ((d*e*Q*Q//(e*Q+V), ceildiv(d*e*Q*Q, e*Q+v)),
                     (d*e*Q*Q//(d*Q-v), ceildiv(d*e*Q*Q, d*Q-V)))
    return speeds


def certify(p, a, rows, speeds, pi):
    x = p**3
    found = []
    assert a[1] <= 16*Q
    for d, ks in rows.items():
        for j, (s, S) in enumerate(speeds[d], start=1):
            if ks is None:
                # k <= r_k <= k+4
                start = max(1, ceildiv((x-1)*Q, S)-4)
                ks_branch = range(start | 1, (x+1)*Q//s+1, 2)
            else:
                ks_branch = ks
            for k in ks_branch:
                r, R = radius(k, a)
                lo, hi = s*r-x*Q*Q, S*R-x*Q*Q
                if lo > Q*Q or hi < -Q*Q:
                    continue
                low = 2*lo*pi[lo < 0]//(Q*Q)
                high = ceildiv(2*hi*pi[hi >= 0], Q*Q)
                # If a perturbed line can enter the window, the shift
                # is <= 1/X by 0 <= B <= 1 and T=2*pi*X.
                high += ceildiv(Q, x)
                if low*p > Q or high*p < -Q:
                    continue
                assert low*p >= -Q and high*p <= Q, (p, d, j, k, low, high)
                found.append((d, j, k, low, high))
    return sorted(found)


def run():
    pi_lo, pi_hi, c_lo, c_hi = constant_bounds(2**22)
    params = {"1": grid(1/pi_hi**2, 1/pi_lo**2), "c*": calibrated()}
    tasks = {(p, key): candidates(p, a) for p in CENTRES for key, a in params.items()}
    ds = set().union(*(set(rows) for rows in tasks.values()))
    speeds = speed_table(ds, (c_lo, c_hi))
    print("P  c  candidate rows   (d, branch, k, lower, upper) in units of 1e-9")
    for (p, key), rows in tasks.items():
        hits = certify(p, params[key], rows, speeds, grid(pi_lo, pi_hi))
        out = [(d, j, k, a//(Q//10**9), ceildiv(b, Q//10**9))
               for d, j, k, a, b in hits]
        print(p, key, len(rows), out)
    return tasks


if __name__ == "__main__":
    run()
