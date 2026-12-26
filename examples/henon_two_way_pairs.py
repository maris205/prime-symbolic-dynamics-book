"""Equal-speed pairs in §12.167. Count the finite reference spectrum exactly."""
from fractions import Fraction as F
from math import isqrt
import numpy as np
from henon_two_way import HEADS, hits, reverse, sigma, rotate, reciprocal, jumps, statistics


def mean_speed_inverse(k, bit):
    assert k >= 8 and k%2 == 0
    ell = 4*(k//4)
    return (reciprocal(k)+reciprocal(k+1))/2 + F(1-2*bit,4*(2*ell)**2)


def route(n,head):
    s = n-n%8
    c = hits(s)
    x,y = rotate(head,c)
    j = 2*((n&1)^x)+(((n>>1)&1)^y)
    shift = (j%2)^sigma(head,c)
    r2 = (n>>2)&1
    return s+2*j+r2,shift,2*j+(r2^shift)


def verify():
    for s in range(8,8*16,8):
        grid = [[route(n,head) for n in range(s,s+8)] for head in HEADS]
        for row in grid:
            assert sorted(a for k,b,a in row) == list(range(8))
            assert sorted(k for k,b,a in row) == list(range(s,s+8))
            inv = [mean_speed_inverse(k-k%2,b) for k,b,a in sorted(row)]
            assert sum(inv)==sum(reciprocal(n) for n in range(s,s+8))
            for j in range(4):
                assert inv[2*j]==inv[2*j+1]
                assert sorted(a for k,b,a in row if k//2==s//2+j)==[2*j,2*j+1]
        for col in zip(*grid):
            assert sorted(a for k,b,a in col)==list(range(8))
    # The numerator of each h=4*r coefficient telescopes between endpoints
    # sin(pi*r*j) and sin(pi*r*(j+1)), both zero.
    for h in range(4,257,4):
        for j in range(4):
            assert h*(2*j)%8==h*(2*j+2)%8==0


def counts(T=2048):
    assert 64<=T<=2048 and T&(T-1)==0
    N = T//2
    stop = 2*T
    out = np.zeros((stop,N),dtype=np.int64)
    for n in range(1,8):
        m = n.bit_length()-1
        M = 1<<m
        h,r = jumps(M,reciprocal(n),stop)
        ev = np.zeros((stop,M),dtype=np.int64)
        np.add.at(ev,(h,r^reverse(n,m)),1)
        out.reshape(stop,8,M,-1)[:] += ev[:,None,:,None]
    for m in range(3,T.bit_length()-1):
        M = 1<<m
        width = M//8
        group = np.zeros((stop,6,width),dtype=np.int64)
        for k in range(M,2*M,2):
            j = (k%8)//2
            c = hits(k-k%8)
            mask = reverse(k//8,m-3)
            for z in (0,1):
                inv = mean_speed_inverse(k,z^(j%2))
                assert 0 < inv < F(1,2*k-1)
                for a in (2*j,2*j+1):
                    h,r = jumps(M,inv,stop,a)
                    np.add.at(group[:,2*c+z],(h,(r%width)^mask),1)
        for c in range(3):
            sel = [2*c+sigma(head,c) for head in HEADS]
            out.reshape(stop,8,width,-1)[:] += group[:,sel,:,None]
    return out.cumsum(axis=0)


def direct(Y,T=64):
    # Sum G for the physical rows and every word; no slot regrouping.
    N=T//2
    for word in range(N):
        head, tail = divmod(word,N//8)
        values = [0]*(2*T)
        for n in range(1,T):
            m=n.bit_length()-1
            M=1<<m
            if M<8:
                t=reciprocal(n)
                r=reverse(n,m)^(tail*M//(N//8))
            else:
                k,b,a=route(n,head)
                t=mean_speed_inverse(k-k%2,b)
                r=a*(M//8)+(reverse(n//8,m-3)^(tail*M//N))
            p,q=t.numerator,t.denominator
            for x in range(2*T):
                u=isqrt(16*M*M*max((x*p)**2-q**2,0))//q
                values[x]+=1+(u-(2*r+1))//(4*M)+(u+(2*r+1))//(4*M)
        assert np.array_equal(values,Y[:2*T,word*(Y.shape[1]//N)])


def summaries(max_T=2048):
    verify()
    y=counts(max_T)
    direct(y)
    out={}
    for j in range(6,max_T.bit_length()):
        t=1<<j
        a=statistics(y,t)
        assert a["W"]==a["Z"]==0
        out[t]=a
    return out


if __name__=="__main__":
    print("T total W Z WZ mixed0 mixed1 mixed2 mse")
    for t,d in summaries().items():
        print(t,*(float(v) for v in d.values()))
        print("exact joint",d["WZ"])
