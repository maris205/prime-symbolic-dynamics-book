"""Exact frequency-by-frequency CRT and Riesz recursion for a local band.

All offsets n are integers. Never form y = 1+n/G in floating point, as
many distinct offsets would round to the centre. Store Fourier coefficients
over one common denominator, then use Fraction for energies. No physical
height weights, angular harmonics outside the band or rounding of return
tables are included.
"""
from argparse import ArgumentParser
from fractions import Fraction
from math import gcd, isqrt, prod


G = 2**127-1
S = 5
M = 16
GROUPS = 32


def prime_groups():
    """Successive blocks of 2*S odd primes starting with 5."""
    primes = []
    p = 5
    while len(primes) < 2*S*GROUPS:
        if all(p % j for j in range(3, isqrt(p)+1, 2)):
            primes.append(p)
        p += 2
    for start in range(0, len(primes), 2*S):
        block = primes[start:start+2*S]
        yield tuple(zip(block[::2], block[1::2]))


def offsets(pairs):
    """CRT with residues -G on C+, G on C-, and zero on all other primes."""
    P = prod(c for pair in pairs for c in pair)

    def projector(c):
        return (P//c)*pow(P//c, -1, c)

    ds = []
    for plus, minus in pairs:
        n = G*(projector(minus)-projector(plus))
        ds.append((n+P//2) % P-P//2)
    return P, ds


def kernel(m):
    """Numerators of J_m at |j| <= 2m-2. The denominator is coeff[0]."""
    triangle = {j: m-abs(j) for j in range(1-m, m)}
    coeff = {}
    for j, a in triangle.items():
        for k, b in triangle.items():
            coeff[j+k] = coeff.get(j+k, 0)+a*b
    assert coeff[0] == m*(2*m*m+1)//3
    return coeff


def energy(spectrum, scale):
    return Fraction(sum(v*v for v in spectrum.values()), scale*scale)


def group(pairs, coeff, verify):
    """Generate W R_s, then add the two positive branches in reverse order."""
    P, ds = offsets(pairs)
    scale = coeff[0]*2**S
    # All coefficients use the denominator scale, including lower levels.
    stages = [{j*P: a*2**S for j, a in coeff.items()}]
    if verify:
        assert gcd(G, P) == 1 and P > 2*M
        for i, d in enumerate(ds):
            assert 0 < 2*abs(d) < P
            for r, (plus, minus) in enumerate(pairs):
                residue = G if i == r else 0
                assert (d+residue) % plus == (d-residue) % minus == 0
    for d in ds:
        prev = stages[-1]
        new = prev.copy()
        for n, a in prev.items():
            assert a % 2 == 0
            for offset in (n+d, n-d):
                new[offset] = new.get(offset, 0)-a//2
        assert len(new) == 3*len(prev)
        stages.append(new)

    current = stages[-1].copy()
    radius = max(map(abs, current))
    assert 64*radius < G
    counts = [len(current)]
    energies = [energy(current, scale)]
    for i in reversed(range(S)):
        for sign, c in zip((1, -1), pairs[i]):
            for n, a in stages[i].items():
                offset = n+sign*ds[i]
                if verify:
                    k, rem = divmod(G+offset, c)
                    assert k > 0 and rem == 0 and k*c-G == offset
                current[offset] = current.get(offset, 0)+a//2
        current = {n: a for n, a in current.items() if a}
        counts.append(len(current))
        energies.append(energy(current, scale))
        if verify:
            assert current == stages[i] and current[0] == scale
            assert energies[-1] == Fraction(2, 3)*energies[-2]

    # Last two branches over five neighbouring teeth, for the figure.
    sample = []
    for n, val in sorted(stages[1].items()):
        if 2*abs(n) < 5*P:
            before = Fraction(val, scale)
            after = Fraction(current.get(n, 0), scale)
            sample.append((Fraction(n, P), before, after-before))
    return dict(P=P, pairs=pairs, ds=ds, counts=counts, energies=energies,
                radius=radius, scale=scale, remaining=current, sample=sample)


def compute(verify=False):
    """First-group stages and exact final energy for each prefix of groups."""
    coeff = kernel(M)
    q = energy(coeff, coeff[0])
    merged = {}
    moduli = []
    residuals = {}
    max_radius = 0
    for count, pairs in enumerate(prime_groups(), 1):
        row = group(pairs, coeff, verify)
        if count == 1:
            first = row
        max_radius = max(max_radius, row["radius"])
        scale = row["scale"]
        if verify:
            assert all(gcd(row["P"], p) == 1 for p in moduli)
            assert row["energies"] == [q*Fraction(3, 2)**l for l in reversed(range(S+1))]
            assert row["counts"] == [(4*M-3)*3**l for l in reversed(range(S+1))]
        moduli.append(row["P"])
        # Each group has amplitude 1/count. Add the target -1 at
        # offset zero in the same common denominator before squaring.
        for n, a in row["remaining"].items():
            merged[n] = merged.get(n, 0)+a
        compensated = merged.copy()
        compensated[0] -= scale*count
        residuals[count] = energy(compensated, scale*count)
        if verify:
            assert len(merged) == 1+count*(4*M-4)
            assert compensated[0] == 0 and residuals[count] == (q-1)/count
    return first, residuals, max_radius


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    first, residuals, radius = compute(args.check)
    print("G, s, m, P_1", G, S, M, first["P"])
    print("C+, C-, d")
    for pair, d in zip(first["pairs"], first["ds"]):
        print(*pair, d)
    print("max |n|, max |n|/G", radius, radius/G)
    print("remaining factors, offsets, energy including centre")
    for i, (count, q) in enumerate(zip(first["counts"], first["energies"])):
        print(S-i, count, q, float(q))
    print("groups, centre, sidelobe energy")
    for n in (1, 2, 4, 8, 16, 17, GROUPS):
        print(n, 0, residuals[n], float(residuals[n]))
    if args.check:
        print("Exact checks passed for all groups and all recursion levels.")
