"""Two-way sieve returns. Exact reference counts at integer heights, nu=1.

Run with Python >= 3.10, NumPy and assertions enabled. Input words are
chronological (most significant bit first). H3=1, H5=2 throughout.
Only the diagnostic MSE against the logarithmic main term uses floats.
"""
from fractions import Fraction
from math import isqrt

import numpy as np


RULES = ("A", "B", "feedback")
HEADS = range(8)


def reverse(x, bits):
    y = 0
    for _ in range(bits):
        y = 2*y + (x & 1)
        x >>= 1
    return y


def hits(s):
    b = 2*s-1
    return int(b % 3 == 1)+int(b % 5 == 2)


def rotate(head, c):
    u, v = head >> 2, (head >> 1) & 1
    return ((u,v), (v,u^v), (u^v,u))[c]


def sigma(head, c):
    return (head & 1) ^ rotate(head, c)[0]


def route(n, head):
    """Return the speed index, sign bit of the inverse shift, and angle cell."""
    s = n-n%8
    assert s >= 8
    c = hits(s)
    x, y = rotate(head, c)
    j = 2*((n & 1)^x) + (((n >> 1) & 1)^y)
    r2 = (n >> 2) & 1
    k = s+4*r2+j
    a = sigma(head, c) ^ (j & 1)
    return k, a, 2*j+(r2^a)


def reciprocal(k, a=None):
    """Return the exact group inverse speed, optionally perturbed."""
    t = (Fraction(1, 2*k-1)+Fraction(1, 2*k))/2
    if a is not None:
        ell = 2*(k//2)
        t += Fraction(1-2*a, 4*(2*ell)**2)
    assert Fraction(1, 2*k) < t < Fraction(1, 2*k-1)
    return t


def check_blocks(T):
    """Check full angle permutations, speed routing and reciprocal mass."""
    for m in range(T.bit_length()-1):
        M = 1 << m
        if M < 8:
            table = np.array([reverse(r,m)^np.arange(M) for r in range(M)])
        else:
            B = M//8
            table = np.empty((M,8,B), dtype=np.int64)
            tail = np.arange(B)
            for s in range(M,2*M,8):
                mask = reverse(s//8,m-3)
                original = sum(reciprocal(n) for n in range(s,s+8))
                for head in HEADS:
                    slots, mass = [], Fraction()
                    for n in range(s,s+8):
                        k,a,p = route(n,head)
                        slots.append(k)
                        mass += reciprocal(k,a)
                        table[n-M,head] = p*B+(mask^tail)
                    assert sorted(slots) == list(range(s,s+8))
                    assert mass == original
            table = table.reshape(M,M)
        assert np.all(np.sort(table, axis=1) == np.arange(M))
        for d in range(1,m+1):
            first = table.T.reshape(-1,1 << d) >> (m-d)
            assert np.all(np.sort(first, axis=1) == np.arange(1 << d))


def jumps(M, t, stop, cell=None):
    """First integer height and angle rank of each jump below stop.

    Across all M midpoints, jump i (zero-based) occurs at
    sqrt((4M)^2+(2i+1)^2)/(4M*t). The order reverses every M jumps.
    """
    p,q = t.numerator, t.denominator
    rad = max(0, ((stop-1)*p)**2-q*q)
    size = (isqrt(16*M*M*rad)//q+1)//2
    if cell is None:
        indices = np.arange(size)
    else:
        # Only the one relevant eighth of each forward or backward pass.
        b = M//8
        whole,rem = divmod(np.arange(((size+M-1)//M)*b), b)
        indices = whole*M + b*np.where(whole % 2,7-cell,cell) + rem
        indices = indices[indices < size]
    base,den = (4*M)**2, 4*M*p
    heights = np.fromiter((isqrt((base+(2*i+1)**2)*q*q-1)//den+1
                           for i in indices.tolist()), dtype=np.int64, count=len(indices))
    whole,pos = divmod(indices,M)
    ranks = np.where(whole % 2,M-1-pos,pos)
    assert not len(heights) or heights[-1] < stop
    if cell is not None:
        assert np.all(ranks//b == cell)
    return heights,ranks


def counts(T):
    """All input words and X=0,...,2T-1. T is the largest window start."""
    T = int(T)
    assert 64 <= T <= 2048 and T & (T-1) == 0
    N,stop = T//2,2*T
    # Each k>=T has m_group>2k-1. T is an aligned block boundary.
    small = np.zeros((stop,N), dtype=np.int64)
    for n in range(1,8):
        m = n.bit_length()-1
        M = 1 << m
        h,r = jumps(M,reciprocal(n),stop)
        ev = np.zeros((stop,M), dtype=np.int64)
        np.add.at(ev,(h,r^reverse(n,m)),1)
        small.reshape(stop,8,M,-1)[:] += ev[:,None,:,None]
    tables = {rule:small.copy() for rule in RULES}
    # For a fixed slot k, the last two rules depend on the input only
    # through sigma and the tail. Aggregate separately per c and sigma.
    classes = np.array([[2*c+sigma(h,c) for h in HEADS] for c in range(3)])
    for m in range(3,T.bit_length()-1):
        M = 1 << m
        b = M//8
        ev_a = np.zeros((stop,M), dtype=np.int64)
        paired = {r:np.zeros((stop,6,b), dtype=np.int64) for r in RULES[1:]}
        for k in range(M,2*M):
            c = hits(k-k%8)
            mask = reverse(k//8,m-3)
            t = reciprocal(k)
            h,r = jumps(M,t,stop)
            # In control A the speed slot is the physical row k.
            inv = np.argsort([route(k,w)[2] for w in HEADS])
            words = b*inv[r//b]+((r % b)^mask)
            np.add.at(ev_a,(h,words),1)
            for a in (0,1):
                cell = 2*(k%4)+(((k >> 2) & 1)^a)
                z = 2*c+(a^(k & 1))
                keep = r//b == cell
                np.add.at(paired["B"][:,z],(h[keep],(r[keep] % b)^mask),1)
                hh,rr = jumps(M,reciprocal(k,a),stop,cell)
                np.add.at(paired["feedback"][:,z],(hh,(rr % b)^mask),1)
        tables["A"].reshape(stop,M,-1)[:] += ev_a[:,:,None]
        for rule,ev in paired.items():
            for sel in classes:
                tables[rule].reshape(stop,8,b,-1)[:] += ev[:,sel,:,None]
    for y in tables.values():
        np.cumsum(y,axis=0,out=y)
    return tables


def direct_check(tables, T=64):
    """Independent verification by sweeping the signed spectral labels l."""
    N = T//2
    for rule,Y in tables.items():
        direct = np.zeros((2*T,N), dtype=np.int64)
        for word in range(N):
            head,tail = divmod(word,N//8)
            for n in range(1,T):
                m = n.bit_length()-1
                M = 1 << m
                if M < 8:
                    rank = reverse(n,m) ^ (tail*M//(N//8))
                    t = reciprocal(n)
                else:
                    k,a,p = route(n,head)
                    rank = p*(M//8) + (reverse(n//8,m-3)^(tail*M//N))
                    t = reciprocal(n if rule == "A" else k, a if rule == "feedback" else None)
                p,q = t.numerator,t.denominator
                for start,step in ((0,1),(-1,-1)):
                    l = start
                    while True:
                        num = q*q*((4*M)**2+(4*M*l+2*rank+1)**2)
                        h = isqrt(num-1)//(4*M*p)+1
                        if h >= 2*T:
                            break
                        direct[h,word] += 1
                        l += step
        assert np.array_equal(direct.cumsum(axis=0),Y[:2*T,::Y.shape[1]//N])


def statistics(Y, T):
    """Exact integer-height averages of variance and first-three-bit projections."""
    N = Y.shape[1]
    y = Y[T:2*T]
    a = y-y[:,:1]
    assert 8*T*(N*int(np.max(abs(a))))**2 < 2**63
    total = N*(a*a).sum(axis=1)-a.sum(axis=1)**2
    q = a.reshape(T,8,-1).sum(axis=2)
    signs = np.array([[(-1)**((h&i).bit_count()) for i in range(1,8)] for h in HEADS])
    energy = (q @ signs)**2
    joint = 8*(q*q).sum(axis=1)-q.sum(axis=1)**2
    assert np.array_equal(joint,energy.sum(axis=1)) and np.all(joint <= total)
    def mean(v):
        return Fraction(int(v.sum()),T*N*N)
    # Walsh masks in binary uvZ order. Single group W uses 010,100,110.
    out = dict(total=mean(total),W=mean(energy[:,[1,3,5]]),Z=mean(energy[:,0]),
               WZ=mean(joint),mixed0=mean(energy[:,4]),mixed1=mean(energy[:,2]),
               mixed2=mean(energy[:,6]))
    assert out["WZ"] == sum(out[k] for k in ("W","Z","mixed0","mixed1","mixed2"))
    x = np.arange(T,2*T)
    bias = y.mean(axis=1)-x*(np.log(x)+np.euler_gamma+np.log(2)-1)
    out["mse"] = float(out["total"])+float(np.mean(bias*bias))
    return out


def summaries(max_T=2048):
    """Return results indexed by T then rule, using one shared sweep."""
    tables = counts(max_T)
    direct_check(tables)
    check_blocks(max_T)
    result = {}
    for j in range(6,max_T.bit_length()):
        T = 1 << j
        result[T] = {rule:statistics(Y,T) for rule,Y in tables.items()}
        for rule in RULES[1:]:
            assert result[T][rule]["W"] == result[T][rule]["Z"] == 0
    return result


def summary(T, rule="feedback"):
    return summaries(T)[T][rule]


if __name__ == "__main__":
    print("T rule total W Z WZ mixed0 mixed1 mixed2 mse")
    for t,by_rule in summaries().items():
        for name,d in by_rule.items():
            print(t,name,*(float(value) for value in d.values()))
            print("exact",*(value for key,value in d.items() if key != "mse"))
