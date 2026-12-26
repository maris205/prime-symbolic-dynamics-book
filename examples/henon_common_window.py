"""Rigorous dyadic integrals for the finite model of §11.32.

Bracket every jump by integer heights in units of 10^-16. At each height
retain all unresolved jumps in the error bound, including coincident ones.
"""
from math import isqrt
from operator import mul
from fractions import Fraction
from henon_common_holes import (np, S, UNIT, DEN, WALSH, ETA, SHIFTED, rank,
                                speed_boxes, projected, cutoffs)

GRID = 10**16
FACTOR = 10**14
S2 = S*FACTOR


def refine(L, E, V, edges):
    """Rayleigh enclosure using the already certified separation from all other eigenvalues."""
    gap = S//10**6
    assert np.all(L[:-1]-E[:-1] > L[1:]+E[1:]+gap)
    assert E.max() < gap
    diag = [S2//j for j in range(1,len(L)+1)]
    pairs = [(int(a),int(b),S2//int(d)) for rows,cols,ds in edges
             for a,b,d in zip(rows,cols,ds[:,0])]
    lower, upper = [], []
    for vec, err in zip(V.T.tolist(), E.tolist()):
        norm2 = sum(v*v for v in vec)
        value = sum(v*v*scale for v,scale in zip(vec,diag) if v)
        value += 2*sum(vec[a]*vec[b]*scale for a,b,scale in pairs if vec[a] and vec[b])
        # Floors of at most nine entries per row perturb the scaled quotient
        # by <=9. One more unit for integer division, then the residual squared.
        center = value//norm2
        width = 10 + (2*err**2*FACTOR+gap-1)//gap
        lower.append(center-width)
        upper.append(center+width)
    return np.array([lower,upper], dtype=object)


def events(n, box, start, stop):
    """Each event is a jump for one state z and one midpoint rank."""
    m = n.bit_length()-1
    M = 1 << m
    width = max(M//4, 1)
    pos = rank(m, np.arange(4)*(1 << (m+m%2))//4, n-M, SHIFTED)//width
    step = (64//width)*(pos == np.arange(M//width)[:, None])
    plain = step @ WALSH.T
    corr = (step*WALSH[0]) @ WALSH.T
    z, col = np.nonzero(np.arange(int(max(stop-start)))[None, :] < (stop-start)[:, None])
    k = start[z]+col
    q, s = divmod(k, M)
    cell = np.where(q % 2, M-1-s, s)//width
    db, dd = plain[cell], corr[cell]*ETA[z, None]
    rad = ((S2*GRID)**2*((4*M)**2+(2*int(j)+1)**2) for j in k)
    roots = [isqrt(r) for r in rad]
    # floor(sqrt(A)/b) = floor(isqrt(A)/b) for positive integral b.
    a = [r//(2*M*int(d)) for r,d in zip(roots, box[z,1])]
    b = [r//(2*M*int(d))+1 for r,d in zip(roots, box[z,0])]
    return np.column_stack((a,b,db,dd))


def exact_dot(dt, v):
    return sum(map(mul, dt.tolist(), v.tolist()))


def interval(boxes, start, stop, a, b):
    assert np.all(stop >= start)
    ev = np.vstack([events(int(n)+1, boxes[:,:,n], start[:,n], stop[:,n])
                    for n in np.flatnonzero(np.any(stop != start, axis=0))])
    assert ev.dtype == np.int64 and np.all(ev[:,0] < ev[:,1])
    assert a*GRID <= ev[:,0].min() and ev[:,1].max() <= b*GRID
    x = np.concatenate(([a*GRID], ev[:,0], ev[:,1]))
    dbd = np.vstack((np.concatenate(projected(start)), np.zeros_like(ev[:,2:]), ev[:,2:]))
    r = np.max(np.abs(ev[:,2:]), axis=1)
    order = np.argsort(x, kind="stable")
    dt = np.diff(x[order], append=b*GRID)
    signals = dbd[order].cumsum(axis=0)
    err = np.concatenate(([0],r,-r))[order].cumsum()
    assert np.array_equal(signals[-1], np.concatenate(projected(stop)))
    assert err[-1] == 0 and err.min() >= 0
    # Conservative overflow check for all products before exact_dot.
    assert max(abs(signals).max(), err.max()) < 10**8
    nonempty = dt > 0
    dt, err = dt[nonempty], err[nonempty]
    base, delta = np.split(signals[nonempty], 2, axis=1)
    bd = (2*base+delta)*delta
    # Each coordinate of b or d differs from the displayed value by <= err.
    error = (2*np.abs(base)+4*np.abs(delta)+3*err[:,None])*err[:,None]
    return [len(ev)] + [exact_dot(dt, v) for v in (
        (base*base).sum(axis=1),
        ((2*np.abs(base)+err[:,None])*err[:,None]).sum(axis=1),
        bd.sum(axis=1), error.sum(axis=1),
        bd[:,1:].sum(axis=1), error[:,1:].sum(axis=1),
        (delta*delta).sum(axis=1),
        ((2*np.abs(delta)+err[:,None])*err[:,None]).sum(axis=1))]


def certified_ratios(t, data):
    """Displayed multiples of 1e-10, with absolute error below 0.001 in these units."""
    expected = {20: (169993,5939,3224), 40: (643701,-2368,275), 80: (2494833,1303,2677)}
    count, raw, centered = expected[t]
    assert count == data[0] and data[1] > data[2]
    for k, target in ((3,raw),(5,centered)):
        for sign in (-1,1):
            for other in (-1,1):
                x = Fraction(10**13*(data[k]+sign*data[k+1]), data[1]+other*data[2])
                assert abs(x-target) < 1
    return raw/1000, centered/1000


def windows():
    boxes = speed_boxes(refine)
    outer = np.stack((boxes[:,0,:]//FACTOR, (boxes[:,1,:]+FACTOR-1)//FACTOR),axis=1).astype(np.int64)
    start = cutoffs(outer, 20*UNIT, half=0)
    for t in (20,40,80):
        total = [0]*9
        for x in range(t,2*t,5):
            stop = cutoffs(outer, (x+5)*UNIT, half=0)
            part = interval(boxes, start, stop, x, x+5)
            total = [s+v for s,v in zip(total,part,strict=True)]
            start = stop
        certified_ratios(t,total)
        yield t, total


if __name__ == "__main__":
    for t, data in windows():
        print("window", t, 2*t, "events", data[0], "denominator", GRID*DEN**2)
        for name, k in zip(("baseline", "net", "centered", "delta square"), (1,3,5,7)):
            val, err = data[k:k+2]
            print(name, val, "+/-", err, "integral",
                  float(Fraction(val,GRID*DEN**2)), "+/-", float(Fraction(err,GRID*DEN**2)))
            if k > 1:
                assert data[1] > data[2]
                ratios = [Fraction(val+e*err,data[1]+f*data[2]) for e in (-1,1) for f in (-1,1)]
                print("  relative range",float(min(ratios)),float(max(ratios)))
