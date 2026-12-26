"""§11.29. Finite Walsh check, two branches of a baker map and contact counts."""
from collections import defaultdict, Counter
from itertools import product
from math import isqrt
from henon_fold import cutoff, read_rank
from henon_align_certificate import SIEVE


def wheel(M, u, h3=1, h5=2):
    t = 2*(M+u)-1
    return int(t % 3 == h3) + int(t % 5 == h5)


def links(M, two=False, rule=SIEVE):
    """Target -> (source, relative sign). Addresses are zero-based except level."""
    ret = {}
    for ell in range(3, M.bit_length()-1):
        d = 1 << (ell-1)
        N = M//(4*d)
        for u in range(d//4):
            c = wheel(M, u)
            shift, e0, e1 = rule[c]
            for I, i in product(range(N), range(2)):
                if two:
                    j, J, sign = i ^ int(c == 2), (I+2*i-1) % N, -1
                    p = 2*I+i
                else:
                    j, J, sign = i, (I-shift) % N, (e0, e1)[i]
                    p = 2*I
                target = (ell+1, J, 8*u+2+j)
                assert target not in ret
                ret[target] = ((ell, p, 4*u), sign)
    counts = Counter(g for g, _ in ret.values())
    assert counts.keys().isdisjoint(ret)
    assert all(h == (1 if two else 2) for h in counts.values())
    return ret


def inverse_test():
    for h3, h5 in product(range(3), range(5)):
        assert Counter(wheel(128, u, h3, h5) for u in range(15)) == {0:8, 1:6, 2:1}
    for N, s, two, hit in product((1, 2, 8), range(2), range(2), range(2)):
        for I, i, t, v in product(range(N), range(2), range(4), range(4)):
            J = (I+2*i-1 if two else I-s) % N
            j = i ^ (hit if two else 0)
            x, y = 4*J+t, 4*j+v
            i2 = y//4 ^ (hit if two else 0)
            I2 = (x//4-2*i2+1 if two else x//4+s) % N
            assert (I2, i2, x % 4, y % 4) == (I, i, t, v)


def walsh(table, routes, project=False):
    """Coefficients times M. Projection groups by last independent gate."""
    M = len(table)
    m = M.bit_length()-1
    coeff = defaultdict(int)
    A = defaultdict(lambda: defaultdict(int))
    ids = {}
    for row, rank in product(range(M), repeat=2):
        terms = [(0, 1)]
        used = 0
        val = table[row][rank]
        for ell in range(1, m+1):
            d = 1 << (ell-1)
            gate = (ell, row//(2*d), rank*d//M)
            src, eps = routes.get(gate, (gate, 1))
            bit = 1 << ids.setdefault(src, len(ids))
            assert not used & bit
            used |= bit
            sign = eps*(1-2*((row//d ^ (rank*2*d//M)) & 1))
            if project:
                assert not routes
                for key, z in terms:
                    A[gate][key] += sign*z*val
            terms += [(key | bit, sign*z) for key, z in terms]
        assert len(terms) == M and used.bit_count() == m
        for key, z in terms:
            coeff[key] += z*val
    assert coeff.pop(0) == sum(map(sum, table))
    return sum(z*z for z in coeff.values()), A


def finite(M, X, synthetic=False):
    """Compare the entire Walsh expansion with the three predicted cross terms."""
    if synthetic:
        table = [[(i*i+7*j+11*i*j+3*j*j) % 17 for j in range(M)] for i in range(M)]
    else:
        cuts = [cutoff(M, n, X) for n in range(M, 2*M)]
        table = [[read_rank(M, k, j) for j in range(M)] for k in cuts]
    base, A = walsh(table, {}, True)
    assert base == sum(z*z for a in A.values() for z in a.values())

    def pair(a, b):
        return 2*sum(z*A[b].get(key, 0) for key, z in A[a].items())

    out = []
    for two in (False, True):
        routes = links(M, two)
        exact, _ = walsh(table, routes)
        terms = [0]*3
        for g, (source, e) in routes.items():
            j = g[2] % 2
            terms[j] += e*pair(source, g)
            if not two and not j:
                other = g[0], g[1], g[2]+1
                assert routes[other][0] == source
                terms[2] += e*routes[other][1]*pair(g, other)
        assert base+sum(terms) == exact
        out.append((terms, exact))
    print("M", M, "synthetic" if synthetic else X, "units 1/M^2", base, *out)
    return base, out


def contacts(d):
    """Equal speed 2n, nu=1. Closed envelopes, not probabilities of a flip."""
    assert d >= 4 and not d & (d-1)
    M, X, N = d**3, 4*d**4, d*d//4
    assert d*d*X == 4*M*M

    def bins(start, length, D):
        n = start+length-1
        lo = isqrt((D*X)**2-4*(D*n)**2-1)//n
        hi = isqrt((D*X)**2-4*(D*start)**2)//start
        return {min(t % (2*D), 2*D-1-t % (2*D)) for t in range(lo, hi+1)}

    def targets(i):
        return bins(M+4*d*i, 4*d, 2*d)

    prev = targets(N-1)
    source = one = both = groups = 0
    for i in range(N):
        n = M+4*d*i
        cur = targets(i)
        found = False
        for a in bins(n, 2*d, d):
            if a % 4:
                continue
            source += 1
            shift = SIEVE[wheel(M, a//4)][0]
            target = prev if shift else cur
            hits = sum(2*a+2+j in target for j in (0, 1))
            one += hits >= 1
            both += hits == 2
            found |= hits == 2
        groups += found
        prev = cur
    assert 0 <= groups <= both <= one <= source and groups <= N
    return N, source, one, both, groups


if __name__ == "__main__":
    inverse_test()
    finite(32, 0, True)
    for M, X in ((32, 720), (64, 810), (128, 2900)):
        finite(M, X)
    print("d, N, source, at least one, both children, distinct successful groups")
    for d in (16, 32, 64, 128, 256, 512, 1024):
        print(d, *contacts(d))
