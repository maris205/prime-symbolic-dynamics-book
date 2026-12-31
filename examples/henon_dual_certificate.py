"""Exact bounds for the first spatial coefficient of a two-harmonic shear.

Python >=3.10. No external dependencies. All assertions use rational bounds.
Use X=a^2, Y=b cos(phi), v=b sin(phi), Z=v^2. The coefficient is
D(t)=2/(ta) <exp(it(a sin(theta)+b sin(2theta+phi))) exp(-i theta)>.
D(-t) is D(t) with Y and v negated. The brackets denote circle average.

Each coefficient of X^x Y^y v^l is real for even l and imaginary for odd
l. We store the real or imaginary part, including its sign. For each
truncation the omitted series has bounded weighted absolute coefficient
sum on the entire box, including the two signed v and Y directions.
Only the phase check uses the disk Y^2+Z <= (13/40)^2.
"""
from collections import defaultdict
from fractions import Fraction as Q
from math import comb, factorial as fac

N = 18
A, B = Q(9, 20), Q(13, 40)
XMIN, XMAX, ZMAX = Q(3, 10)**2, A*A, B*B
BOX = ((XMIN, XMAX), (-B, B), (Q(0), ZMAX))
WEIGHTS = (XMAX, B, B)


def degree(key):
    x, y, v = key
    return 2*x+y+v


def norm(poly, weighted=True):
    """Coefficient l1 with (1+degree) if weighted. Both are submultiplicative."""
    return sum(abs(c)*XMAX**x*B**(y+v)*(1+(2*x+y+v if weighted else 0))
               for (x, y, v), c in poly.items())


def dseries(t):
    """Jacobi-Anger expansion; r=1-2j is odd. Pull out ta/2."""
    p = defaultdict(Q)
    for j in range(-N, N+1):
        r = 1-2*j
        i, l = abs(r), abs(j)
        for h in range(N+1):
            for k in range(N+1):
                n = i+l-1+2*(h+k)
                if n > N:
                    break
                sign = (-1)**(max(-j, 0)+max(-r, 0)+h+k)
                c = Q(t, 2)**n * sign / (fac(h)*fac(i+h)*fac(k)*fac(l+k))
                # (Y+i sign(j) v)^l (Y^2+v^2)^k
                for u in range(l+1):
                    for z in range(k+1):
                        key = ((i-1)//2+h, l-u+2*(k-z), u+2*z)
                        p[key] += c*comb(l, u)*comb(k, z)*(-1)**(u//2+(u if j<0 else 0))
    # Equivalently D(t) is the average of
    # (1-e^{-iy}) sinc(ta sin(y/2)) exp(it(Y sin y + v cos y)).
    # At degree n its l1 contribution is <= 2 (|t|(A+2B))^n / n!
    # by termwise expansion, also valid for complex formal variables.
    m = N+1
    h = abs(t)*(A+2*B)
    ratio = (m+2)*h/(m+1)**2
    assert ratio < 1
    return dict(p), 2*(1+m)*h**m/fac(m)/(1-ratio)


def flip(s, conjugate=False):
    p, err = s
    return ({(x, y, v): c*(-1)**(v if conjugate else y+v)
             for (x, y, v), c in p.items()}, err)


def combine(a, b, scale=1, div=1):
    out = defaultdict(Q, a[0])
    for key, val in b[0].items():
        out[key] += scale*val
    return ({key: val/div for key, val in out.items() if val},
            (a[1]+abs(scale)*b[1])/div)


def multiply(a, b, weighted=True):
    """For products involving a derivative use only the unweighted norm."""
    p, e = a
    q, f = b
    err = e*norm(q, weighted)+f*norm(p, weighted)+e*f
    # Add a majorant for all high-degree terms of the polynomial product.
    def masses(r):
        m = defaultdict(Q)
        for key, v in r.items():
            x, y, z = key
            m[degree(key)] += abs(v)*XMAX**x*B**(y+z)
        return m
    mp, mq = masses(p), masses(q)
    err += sum(r*s*(1+(i+j if weighted else 0))
               for i, r in mp.items() for j, s in mq.items() if i+j>N)
    buckets = defaultdict(list)
    for (x,y,z), c in q.items():
        buckets[2*x+y+z].append((x, y, z, c))
    out = defaultdict(Q)
    for (x,y,z), c in p.items():
        for h in range(N+1-2*x-y-z):
            for i, j, k, d in buckets.get(h, ()):
                out[x+i,y+j,z+k] += (-1)**(z*k)*c*d
    return {k: v for k, v in out.items() if v}, err


def derivative(s, i):
    """Real series even in v. Output error is in the unweighted norm."""
    out = {}
    for key, c in s[0].items():
        assert key[2]%2 == 0
        shift = 2 if i==2 else 1
        if key[i] >= shift:
            k = list(key)
            k[i] -= shift
            out[tuple(k)] = c*(key[i]//shift)
    return out, s[1]/(XMAX, B, ZMAX)[i]


def wronskian(s, g, i):
    """Numerator of the ith partial derivative of g/s."""
    return combine(multiply(s, derivative(g, i), False),
                   multiply(g, derivative(s, i), False), -1)


def bounds(s, box=BOX, imag=False, divide_y=False):
    """Translate to the box center. For imaginary part first divide by v."""
    p, err = s
    u, w = int(imag), int(divide_y)
    p = {(x, y-w, (z-u)//2): c for (x, y, z), c in p.items() if z%2==u}
    assert all(min(k)>=0 for k in p)
    err /= B**(u+w)
    for i, (low, high) in enumerate(box):
        center = (low+high)/2
        if not center:
            continue
        q = defaultdict(Q)
        for key, c in p.items():
            n = key[i]
            for j in range(n+1):
                k = list(key)
                k[i] = j
                q[tuple(k)] += c*comb(n, j)*center**(n-j)
        p = q
    mid = p.pop((0, 0, 0), 0)
    radii = [(high-low)/2 for low, high in box]
    err += sum(abs(c)*radii[0]**x*radii[1]**y*radii[2]**z
               for (x,y,z), c in p.items())
    return mid-err, mid+err


def verify():
    assert __debug__, "Use Python with assertions enabled."
    d, h = dseries(1), dseries(2)
    m, n = (multiply(c, flip(c, True)) for c in (d,h))
    s = combine(m, flip(m), 1, 2)
    g = combine(n, flip(n), 1, 2)
    e = combine(flip(m), m, -1, 2)
    xs = multiply(({(1,0,0): Q(1)}, Q(0)), s)
    def check(name, interval, lo, hi):
        print(name, tuple(round(float(v), 8) for v in interval))
        assert Q(lo) < interval[0] <= interval[1] < Q(hi), name
    check("S1", bounds(s), ".89", "1.01")
    for i in range(3):
        check("partial XS1", bounds(derivative(xs, i)),
              (".85","-.033","-.051")[i], ("1",".033",".051")[i])
        check("S1^2 partial (E/S1)", bounds(wronskian(s,e,i)),
              ("-.015",".75","-.041")[i], (".015","1.06",".041")[i])
        check("S1^2 partial (S2/S1)", bounds(wronskian(s,g,i)),
              ("-.80","-.49","-.78")[i], (".80",".49","-.42")[i])

    neg = (BOX[0], (-B,Q(0)), BOX[2])
    check("|D(2)|^2", bounds(n, neg), ".63", "1.48")
    for i, limit in enumerate(("1.39","2.26","1.80")):
        check("partial |D(2)|^2", bounds(derivative(n,i), neg), "-"+limit,limit)

    # H = D(2)^2 conj(D(1))^3 D(-1).
    c = flip(d, True)
    H = multiply(multiply(h,h), multiply(multiply(c,c),multiply(c,flip(d))))
    for j in range(4):
        maxz = ZMAX*(1-Q(j,4)**2)
        cell = (BOX[0], (-B*(j+1)/4,-B*j/4), (Q(0),maxz))
        low, _ = bounds(H, cell)
        p, q = bounds(H, cell, True)
        print("H, cell", j, tuple(round(float(v), 8) for v in (low,p,q)))
        assert low>0
        assert min(p,0)**2*maxz < (low*Q(".02"))**2
        assert max(q,0)**2*maxz < (low*Q(".14"))**2
    print("All rational coefficient and phase bounds verified.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    verify()
