"""Growing dyadic equal-speed groups, nu=1, no potential.

Each group uses one independent continuous uniform shift. The first two
moments are integrated analytically; only their evaluation uses float64.
Integer heights in [T,2T) are a diagnostic, not a continuous-window proof.
Run with Python >=3.10, NumPy, and assertions enabled.
"""
from fractions import Fraction
from math import isqrt, log, sqrt

import numpy as np


ALPHAS = (Fraction(1, 3), Fraction(1, 2), Fraction(2, 3))


def groups(alpha, stop):
    """Yield (M, L, 1/h array) for complete dyadic blocks possibly active."""
    a = Fraction(alpha).limit_denominator(10**6)
    assert 0 <= a <= 1
    m = 0
    while 2*(1 << m)-1 < stop:
        M = 1 << m
        L = 1 << (m*a.numerator//a.denominator)
        labels = np.arange(2*M-1, 4*M-1, dtype=np.float64)
        inv = (1/labels).reshape(M//L, 2*L).mean(axis=1)
        assert np.all(inv[:-1] > inv[1:]) and inv[0] < 1/(2*M-1)
        yield M, L, inv
        m += 1


def series(alpha, start=256, stop=131072):
    """Integer X, S(X), S(X)-M(X), Var(Y(X)) on [start,stop)."""
    assert 1 <= start < stop
    x = np.arange(start, stop, dtype=np.int64)
    means = np.zeros(len(x), dtype=np.float64)
    variances = np.zeros_like(means)
    for M, L, inv in groups(alpha, stop):
        # At most 2^17 elements in the usual temporary arrays. The lower
        # bound 2M-1 on h avoids visiting heights below the block threshold.
        step = max(1, (1 << 17)//len(inv))
        for first in range(max(0, 2*M-1-start), len(x), step):
            sl = slice(first, first+step)
            y = x[sl, None]*inv
            z = (y-1)*(y+1)
            np.maximum(z, 0, out=z)
            np.sqrt(z, out=z)
            z *= 2*L
            means[sl] += z.sum(axis=1)
            z -= np.floor(z)
            variances[sl] += (z*(1-z)).sum(axis=1)
    main = x*(np.log(x)+np.euler_gamma+log(2)-1)
    return x, means, means-main, variances


def summaries(max_T=65536, alphas=ALPHAS):
    """Return table[T][alpha] = {var, bias2, mse}; all are window means."""
    assert max_T >= 256 and max_T & (max_T-1) == 0
    out = {1 << j: {} for j in range(8, max_T.bit_length())}
    for alpha in alphas:
        _, _, bias, var = series(alpha, 256, 2*max_T)
        for t in out:
            sl = slice(t-256, 2*t-256)
            v = float(var[sl].mean())
            b = float((bias[sl]**2).mean())
            out[t][alpha] = dict(var=v, bias2=b, mse=v+b)
    return out


def count(num, den, p):
    """G(num/den, p/den), with endpoints included."""
    return 1+(num+p)//(2*den)+(num-p)//(2*den)


def check_fold():
    # Shift w=p/q, angles (jq+p)/(Lq) or (jq+q-p)/(Lq).
    # Direct signed distance labels, repeated values retained. The integer
    # grid of thresholds contains every jump, including endpoint ties.
    for L in (1, 2, 4, 8, 16, 32, 64):
        for q in (2, 5, 8):
            for p in range(1, q):
                labels = [j*q+(q-p if j%2 else p) for j in range(L)]
                distances = sorted(abs(2*k*L*q+d) for d in labels for k in range(-3, 4))
                n = 0
                for num in range(4*L*q+1):
                    while distances[n] <= num:
                        n += 1
                    assert n == count(num, q, p)
    # A rational folded threshold num/Q can be integrated by all Q
    # midpoint shifts exactly. Its only discontinuity lies on a grid line.
    Q = 32
    for num in range(7*Q):
        counts = [count(2*num, 2*Q, 2*p+1) for p in range(Q)]
        r = num % Q
        assert sum(counts) == num
        assert Q*sum(t*t for t in counts)-num*num == r*(Q-r)


def check_speeds():
    # Compare with exact rational harmonic means and independently take
    # square roots by integer division. Include a block with a single group.
    for alpha in (*ALPHAS, Fraction(1)):
        xs, means, _, variances = series(alpha, 1, 129)
        speeds = []
        for M, L, inv in groups(alpha, 129):
            for i, approx in enumerate(inv):
                s = M+i*L
                t = sum(Fraction(1, j) for j in range(2*s-1, 2*(s+L)-1))/(2*L)
                assert abs(float(t)-approx) < 1e-15
                speeds.append((L, t.numerator, t.denominator))
        scale = 10**14
        for x, mean, var in zip(xs.tolist(), means, variances):
            z = [isqrt((2*L*scale)**2*max(0, (x*p)**2-q*q))//q
                 for L, p, q in speeds]
            r = [v % scale for v in z]
            assert abs(sum(z)/scale-mean) < 1e-10
            assert abs(sum(v*(scale-v) for v in r)/scale**2-var) < 1e-10


if __name__ == "__main__":
    check_fold()
    check_speeds()
    print("Exact fold, endpoint, moment and independent speed checks passed.")
    print("T alpha mean_variance mean_bias_squared mse rms_over_T_quarter")
    for T, row in summaries().items():
        for alpha, d in row.items():
            print(T, alpha, *(f"{v:.9g}" for v in d.values()), f"{sqrt(d['mse']/sqrt(T)):.8f}")
