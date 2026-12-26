"""Exact finite checks for §§12.160-166; run without -O on Python >=3.10."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def transitions():
    """All third-bit tables for one fixed W, and all internal collisions."""
    hist = Counter()
    for first in product((0,1),repeat=4):
        word = first + tuple(1-t for t in first)
        tables = [[2*(d%4)+(word[d]^sigma) for d in range(8)] for sigma in range(2)]
        assert all(sorted(row)==list(range(8)) for row in tables)
        count = 0
        for d in range(7):
            # Extremal delta=1. Even left endpoint uses state 1, odd uses 0.
            sigma = 1-(d%2)
            def twice(j):
                return 4*j-1-2*(-1)**(sigma^(j%2))
            assert twice(d)==twice(d+1)
            a,b = tables[sigma][d:d+2]
            same = ((a//2+a)%2)==((b//2+b)%2)
            assert same == (word[d]!=word[d+1])
            count += int(same)
        assert count > 0
        hist[count] += 1
    assert sum(hist.values())==16
    return dict(sorted(hist.items()))


def constants():
    # Strict rational comparison with sqrt(2) and pi.
    root = F(1415,1000)
    assert F(1414,1000)**2 < 2 < root**2
    cost = [0,root,2,2+root,0,2+root,2,root]
    higher = sum(F(cost[h%8],h*h) for h in range(2,65))+(2+root)/64
    assert higher < F(1336,1000)
    single = 3-F(22,7)**2/4
    assert single > F(1,2)
    assert 2*single > 1
    assert F(16*16,18*19) > F(1,2)
    assert F(28,15)**2 / 16 < F(1,4)
    assert 2*F(1,20)*(F(1,9)+F(1,25)) <= F(1,4)/16
    return float(higher),single


def hit_frequencies():
    for h3,h5 in product(range(3),range(5)):
        c = [int((16*j-1)%3==h3)+int((16*j-1)%5==h5) for j in range(1,16)]
        assert [c.count(i) for i in range(3)] == [8,6,1]


def masks():
    heads = list(product((0,1),repeat=3))
    masks = [(u^z,v^z,u^v^z) for u,v,z in heads]
    assert sorted(masks)==heads


if __name__ == "__main__":
    hit_frequencies()
    masks()
    print("Number of reinforcing internal pairs -> number of third-bit tables", transitions())
    print("Four-cell upper bound and eight-cell retained fraction", constants())
