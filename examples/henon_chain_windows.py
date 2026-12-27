"""Four consecutive resonant packets. Python >=3.10, NumPy, mpmath.

nu=1, alpha=1/4, R=N^(9/5), original (unshifted) harmonic group speeds.
The angle integral is analytic. For r<=60 evaluate every group separately.
For larger r, compress the within-packet slope variations and bound the
resulting change in the window integral. Bounds exclude floating roundoff.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from math import isqrt, sqrt

import mpmath as mp
import numpy as np

PAIRS = tuple(combinations(range(4), 2))
DEFAULT = (12, 24, 36, 48, 60, 72, 96, 120, 144, 180,
           216, 240, 288, 360, 420, 480, 540, 600)
PRIMITIVE = 1/(36*sqrt(3))  # sup |B3/3|


def bern(t):
    v = t % 1
    return v*(v-1)+(F(1, 6) if isinstance(t, F) else 1/6)


@dataclass(frozen=True)
class Packet:
    n: int
    h: int
    K: int
    delta: F


def possible_incoming(r, n, K):
    """Can any earlier packet centre reach this *whole* packet?

    Invert each potential t -> 11**j * t on the odd labels.
    Allow two extra hits at every head for a conservative exclusion.
    """
    lo = 2*(n - K//2) + 1
    for j in range(1, isqrt(r)+3):
        p = 11**j
        a = (lo+p-1)//(2*p)
        b = (lo+2*K-2-p)//(2*p)
        if a > b:
            continue
        for s in range(max(a.bit_length()-1, 1), b.bit_length()):
            k = 1 << max(1, s//12)
            x = max(1 << s, a)
            x += (k//2-x) % k
            if x <= min(b, (2 << s)-1) and j <= isqrt(s)+2:
                return True
    return False


def packets(r):
    """Follow the odd address t=2n+1, with t' = 11t."""
    assert r >= 12 and r % 12 == 0
    N = 1 << r
    K = 1 << (r//12)
    n = 5*N//4+K//2
    while possible_incoming(r, n, K):
        n += K
    delta = F(0)
    out = []
    for offset in (0, 3, 7, 10):
        d = n.bit_length()-1
        assert d == r+offset and (1 << max(1, d//12)) == K
        m = next(m for m in range(d, 2*d+1) if m-m//4 == d)
        out.append(Packet(n, 2 << (m//4), K, delta))
        delta = (delta + F(1, 2)) % 1
        n = 11*n+5
    return out


def limit(r=12):
    """Independent-packet limit, joint limit and six off-diagonal entries."""
    rows = packets(r)
    cov = {}
    for i, j in PAIRS:
        a = 11**(j-i)
        b = rows[j].K//rows[i].K
        cov[i, j] = bern(b*rows[i].delta-a*rows[j].delta)/(a*b)
    return F(2, 3), F(2, 3)+2*sum(cov.values()), cov


def late_bound(r):
    """§12.197 (10), with R=h_Q(2n_Q+1), using rational inequalities."""
    p, q = packets(r)[:2]
    R = q.h*(2*q.n+1)

    def speeds(row):
        left = row.n-row.n % row.K
        return F(row.h*left-1, R), F(row.h*(left+row.K)-2, R)

    x, y = speeds(p)
    z, w = speeds(q)
    assert y*y <= F(1, 1000) and F(24, 100) <= z*z <= w*w <= F(26, 100)
    assert w*p.h <= F(1005, 1000)*11*x*q.h
    assert q.h == 2*p.h == 2*p.K**4
    # L+ >= 11h_Q/2, L- >= 11h_Q/100, 2A<0.033.
    bound = F(33, 1000)*F(102*p.K*q.K, 121*q.h)
    assert bound < F(14, 1000*p.K**2)
    return F(14, 1000*p.K**2)


def _data(r):
    """Return active rows. Separate the huge common linear carrier first."""
    result = []
    with mp.workdps(70):
        R = mp.power(2, mp.mpf(9)*r/5)
        for p in packets(r):
            n, h, K = p.n, p.h, p.K
            first = n-n % K
            carrier = R/(n+mp.mpf('.5'))
            slopes = [R*(mp.digamma(h*(first+j)+h-1)-mp.digamma(h*(first+j)-1))
                      for j in range(K)]
            if 2*max(slopes) <= h:
                break
            assert min(slopes) > h
            result.append((p, np.array([float(t) for t in slopes]),
                           np.array([float(t-carrier) for t in slopes]), float(carrier % 2)))
    return result


def _report(r, variances, cov, error):
    ind = sum(variances)
    joint = ind+2*sum(cov.values())
    return dict(n=packets(r)[0].n, K=packets(r)[0].K, active=len(variances),
                ind=ind, joint=joint, change=joint-ind, bound=error,
                packet=tuple(variances), cov=cov)


def _direct(r, samples):
    """Full unsplit angular covariance and midpoint heights, small r only."""
    assert r in (12, 24)
    data = _data(r)
    x = 1+(np.arange(samples)+.5)/samples
    z = []
    for p, slopes, _, _ in data:
        t = slopes[:, None]*x
        z.append(np.sqrt((t-p.h)*(t+p.h)))
    var, cov = [], {}
    for i, (p, _, _, _) in enumerate(data):
        for j in range(i, len(data)):
            other = data[j][0]
            a = 11**(j-i)
            v = 0.
            for u, s in enumerate(z[i]):
                for w, t in enumerate(z[j]):
                    phase = float((u+p.delta)/p.K-a*(w+other.delta)/other.K)
                    diff = (s-a*t)/2
                    total = (s+a*t)/2
                    v += float((bern(phase+diff)+bern(phase-diff)-
                                bern(phase+total)-bern(phase-total)).mean())/(2*a)
            if i == j:
                var.append(v)
            else:
                cov[i, j] = v
    return _report(r, var, cov, None)


def _arrays(p, slope, shift, x):
    """K/2 times the residual z_j - carrier*x, and derivative bounds."""
    K, h = p.K, p.h
    linear = slope[:, None]*x
    z = np.sqrt((linear-h)*(linear+h))
    d = K/2*(shift[:, None]*x-h*h/(linear+z))
    avg = d.mean(axis=0)
    e = d-avg
    root = np.sqrt((slope-h)*(slope+h))
    # residual derivative is shift + slope*h^2/(z*(slope*x+z)).
    upper = shift+slope*h*h/(root*(slope+root))
    dmax = max(abs(shift).max(), abs(upper).max())
    return avg, e, float(dmax)


def _grid(M, e, f, a, sign):
    """Sum B2((M+u-a*v+sign*(e[u]-a*f[v]))/K) in linear time.

    The unperturbed sum is B2(M) since gcd(a,K)=1. The first derivatives
    cancel because both perturbations have zero mean; keep the quadratic
    term. Only pairs with u-a*v = -round(M) mod K can cross an integer.
    """
    K = len(e)
    value = bern(M)+np.mean(e*e, axis=0)+a*a*np.mean(f*f, axis=0)
    if e is f:
        # Diagonal pairs are unperturbed, all other pairs stay in one cell.
        assert 2*np.max(np.abs(e)) < 1
        return value
    margin = np.max(np.abs(e))+a*np.max(np.abs(f))
    assert margin < .5
    nearest = np.rint(M).astype(np.int64)
    d = M-nearest
    sel = np.flatnonzero(abs(d) <= margin)
    if sel.size:
        side = np.where(d[sel] < 0, -1., 1.)
        loss = np.zeros(len(sel))
        for v in range(K):
            u = (a*v-nearest[sel]) % K
            off = sign*(e[u, sel]-a*f[v, sel])
            loss += np.maximum(-side*(d[sel]+off), 0)
        value[sel] -= 2/K*loss
    return value


def _ibp(first, second, a, sign):
    """Estimate the integral of the two endpoint terms of one packet pair.

    sign = +1 is a sum phase, -1 a fast difference phase. The second
    integration by parts only needs a bound H for |D''| and for the
    integral of |D'''|. It gives an error (3H/L^3+3H^2/L^4)/360,
    using the bound 1/360 for the periodic B4/12.
    """
    p, s, shift, cs = first
    q, t, shift2, ct = second
    K = p.K
    theta = (np.arange(K)+float(p.delta))/K
    omega = (np.arange(K)+float(q.delta))/K
    offset = (theta[:, None]-a*omega) % 1

    def row(s, h, x, offset, carrier):
        z = np.sqrt((s*x-h)*(s*x+h))
        # Reduce the linear carrier modulo 2 only at x=1,2. For a
        # difference, the large derivative cancels identically.
        phase = (carrier+offset)*x-h*h/(s*x+z)
        deriv = s*s*x/z if sign > 0 else offset+s*h*h/(z*(s*x+z))
        return phase, deriv, (s*h/z)**2/z

    def primitive(x):
        v = x % 1
        return v*(v-.5)*(v-1)/3

    terms = 0.
    H = None
    for x in (1, 2):
        z, g, h = row(s, p.h, x, shift, cs)
        w, b, c = row(t, q.h, x, shift2, ct)
        if x == 1:
            H = (max(h)+a*max(c))/2
            if sign > 0:
                lower = (min(s)+a*min(t))/2
            else:
                lower = (a*min(row(t, q.h, 2, shift2, ct)[1])-max(g))/2
                assert lower > 0
        D = (z[:, None]+sign*a*w)/2
        deriv = (g[:, None]+sign*a*b)/2
        terms += (2*x-3)*float(np.sum(
            (primitive(offset+D)-primitive(offset-D))/deriv))/(2*a)
    bound = K*K/a*(3*H/lower**3+3*H**2/lower**4)/360
    return terms, float(bound)


def _split(r, samples):
    """Slow differences at midpoints plus fast-phase boundary terms.

    The midpoint error is at most Var(f')/(8*samples^2). For B2(D),
    |D'|<=L, Var(D')<=2L and at most two monotonic pieces give the
    bound 4L^2+6L on Var(f'). D' has at most one zero by squaring.
    Within one packet D' is monotone; the common large derivative
    cancels and the remaining bound follows by differentiating z' in s.
    """
    data = _data(r)
    K = data[0][0].K
    var = [0.]*len(data)
    cov = {ij: 0. for ij in PAIRS if ij[1] < len(data)}
    error = 0.
    fast = set()
    for i, (p, s, _, _) in enumerate(data):
        for j in range(i, len(data)):
            q, t, _, _ = data[j]
            a = 11**(j-i)
            total, bound = _ibp(data[i], data[j], a, 1)
            error += (1 if i == j else 2)*bound
            if i == j:
                var[i] = -total
            else:
                cov[i, j] = -total
                if a*q.h*q.h/(4*min(t)) > 600:
                    diff, bound = _ibp(data[i], data[j], a, -1)
                    cov[i, j] += diff
                    error += 2*bound
                    fast.add((i, j))
    for start in range(0, samples, 8192):
        x = 1+(np.arange(start, min(start+8192, samples))+.5)/samples
        arrays = [_arrays(*t[:3], x) for t in data]
        for i, (p, s, shift, _) in enumerate(data):
            y, e, l = arrays[i]
            assert min(s) > sqrt(2)*p.h
            for j in range(i, len(data)):
                if (i, j) in fast:
                    continue
                q, t, _, _ = data[j]
                z, f, b = arrays[j]
                a = 11**(j-i)
                phase = float(p.delta-a*q.delta)
                if start == 0:
                    if i == j:
                        L = np.ptp(shift)/2
                    else:
                        L = (l+a*b)/2
                    slow = (4*L*L+6*L)/(8*samples*samples)
                    error += (1 if i == j else 2)*K*K/a*slow
                amount = 0.
                for sign in (-1, 1):
                    M = phase+sign*(y-a*z)
                    value = _grid(M, e, f, a, sign)
                    amount += float(value.sum())/(2*a*samples)
                if i == j:
                    var[i] += amount
                else:
                    cov[i, j] += amount
    return _report(r, var, cov, float(error))


def _large_data(r):
    """Compress a huge packet to a common carrier and a short linear ramp.

    With m=n+1/2 and |p/h-m|<=K+2, expand 1/(p/h) through
    the linear term. Then replace sqrt((s*x)^2-h^2) by s*x-h^2/(2*s*x)
    and replace s by R/m only in the last term. The pointwise error
    is bounded by 'err' below, before multiplying by K^2 in a pair.
    All common linear carriers cancel in each difference phase.
    """
    out = []
    with mp.workdps(70):
        R = mp.power(2, mp.mpf(9)*r/5)
        for p in packets(r):
            K, h = p.K, mp.mpf(p.h)
            m = p.n+mp.mpf('.5')
            L, mu = R/m, R/m**2
            D = K+2
            lower = R/(m+D)
            assert lower > h
            C = h*h/(2*L)
            err = 2*mu*D**2/(m-D)+C*D/m+h**4/(2*lower**3)
            mean = mu*(p.n % K-mp.mpf(K-1)/2+mp.mpf('1.5')/h)
            out.append(tuple(map(float, (p.delta.numerator/p.delta.denominator,
                                          K*mean/2, K*C/2, -K*K*mu/2, lower, err))))
    return out


def _large_pair(i, j, a, K, x):
    """Pair covariance after slope compression; include the clipping error.

    In units of one angular cell the mean difference is delta + b*x + c/x.
    For a given x the centered perturbation has magnitude <=H<1/2. The
    integer crossing is a ramp of height <=2H; it is zero outside H of a
    lattice point. Within a crossing, v ranges over K points, u=a*v-p mod K.
    """
    ph, m, curvature, U, s, e = i
    ph2, m2, curvature2, V, t, f = j
    # Drop the true fast sum with monotone derivative >=(s+a*t)/2.
    # Replacing each z by its model costs <=(e+a*f)/2 per slow B2.
    error = K*K/a*(4*PRIMITIVE/(s+a*t)+(e+a*f)/2)
    V *= a
    H = abs(U)+abs(V)
    assert H < .5
    # Integrate the quadratic term exactly.
    value = (U*U+V*V)*(1.-1./K**2)*7/36
    if i is j:  # no diagonal crossing since u=v at the closest grid point
        return 1/6+value, error
    delta = (ph-a*ph2) % 1
    b, c = m-a*m2, a*curvature2-curvature
    assert c > 0
    low, high = c/4-abs(b), c+abs(b)
    # delta is an integer or half-integer. The two signs have equal
    # Bernoulli base terms, but their grid-crossing remainders may differ.
    samples = len(x)
    if low > 50:
        # Integrate B2(delta + b*x+c/x) by parts twice, as in _ibp.
        for w in (1, 2):
            frac = (delta+b*w+c/w) % 1
            value += (2*w-3)*frac*(frac-.5)*(frac-1)/(3*(b-c/w**2))
        error += (6*c/low**3+12*c*c/low**4)/(360*a)
    else:
        value += float(bern(delta+b*x+c/x).mean())
        error += (4*high**2+6*high)/(8*samples*samples*a)
    skip = 2*H
    if low > 0:
        skip *= min(1., 2*H*(c/2+abs(b)+2)/low)
    # Remainder is continuous even across integer changes of the
    # nearest grid point, since sum_v e[u(v)]-f[v] = 0.
    cost = (high+H)/(2*samples)
    if skip <= cost or skip/a < 1.e-8:
        return value/a, error+skip/a

    for sign in (-1, 1):
        M = delta+sign*(b*x+c/x)
        p = np.rint(M)
        d = M-p
        hit = np.flatnonzero(abs(d) < H)
        if not len(hit):
            continue
        side = np.where(d[hit] < 0, -1., 1.)
        L = min(K, 2048)
        v = np.arange(L)/L
        center = .5-.5/K
        base = (a*np.arange(L) % L)/L
        total = 0.
        for start in range(0, len(hit), 512):
            sl = slice(start, start+512)
            ids = hit[sl]
            u = (base[None, :]-p[ids, None]/K) % 1
            shift = sign*x[ids, None]*(U*(u-center)-V*(v-center))
            total -= np.maximum(-side[sl, None]*(d[ids, None]+shift), 0).sum()
        value += float(total)/(samples*L)
        # When L<K the dyadic left subsample and full grid differ by
        # at most total variation / L. The wrapped ramp has a jumps.
        if L < K:
            error += 2*(2*a*abs(U)+abs(V))*len(hit)/(L*samples*a)
    return value/a, error+cost/a


def _large(r, samples):
    data = _large_data(r)
    x = 1+(np.arange(samples)+.5)/samples
    K = 1 << (r//12)
    diag, cov, error = [], {}, 0.
    for i in range(4):
        for j in range(i, 4):
            val, err = _large_pair(data[i], data[j], 11**(j-i), K, x)
            if i == j:
                diag.append(val)
            else:
                cov[i, j] = val
            error += err*(1 if i == j else 2)
    return _report(r, diag, cov, error)


def windows(powers=DEFAULT, samples=131073):
    """Return dict[r] with ind, joint, change=joint-ind, bound, packet, cov.

    Each bound covers each of the three displayed aggregate values.
    The quadrature and approximation bounds do not cover floating roundoff.
    """
    assert samples > 0
    return {r: (_split if r <= 60 else _large)(r, samples) for r in powers}

def check():
    """Regression checks, including all pair signs and an unsplit window."""
    assert limit()[:2] == (F(2, 3), F(834, 1331))
    for r in DEFAULT:
        assert 0 < late_bound(r) < F(1, 132)
    rng = np.random.default_rng(12345)
    for K in (2, 4, 8):
        M = np.array([0., -.02, .01, .71, 1.001, -3.99])
        for a in (1, 11, 121, 1331):
            e, f = rng.uniform(-.05, .05, (2, K, len(M)))
            e = e-e.mean(axis=0)
            f = (f-f.mean(axis=0))/a
            for sign in (-1, 1):
                expected = sum(bern((M+u-a*v+sign*(e[u]-a*f[v]))/K)
                               for u in range(K) for v in range(K))
                np.testing.assert_allclose(_grid(M, e, f, a, sign), expected,
                                           atol=5.e-12, rtol=0.)
    for r, active in ((12, 2), (24, 3), (36, 4)):
        assert len(_data(r)) == active
    for small, other, tol in ((_split(12, 65537), _direct(12, 65537), 3.e-6),
                              (_split(72, 32769), _large(72, 32769), 5.e-5)):
        for key in ("ind", "joint", "change"):
            assert abs(small[key]-other[key]) < tol


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--powers", nargs="+", type=int, default=DEFAULT,
                        help="positive multiples of 12, tested through 600")
    parser.add_argument("--samples", type=int, default=131073)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check:
        check()
        print("Checks passed")
    print("  r   K    active    independent          joint          change   error bound")
    for r, row in windows(args.powers, args.samples).items():
        print(f"{r:3d} 2^{r//12:<3} {row['active']:6d} {row['ind']:14.10f} "
              f"{row['joint']:14.10f} {row['change']:+15.10f} {row['bound']:12.3g}")
    independent, joint, _ = limit()
    print(f"Limit  independent={independent}  joint={joint}  change={joint-independent}")
