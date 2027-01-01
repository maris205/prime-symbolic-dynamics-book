"""Small independent checks for §§12.438–440, 443 and 445. Run with Python 3.10+."""
from cmath import exp, pi
from fractions import Fraction as Q
from math import gcd, isclose


def e(x):
    return exp(2j*pi*float(x % 1))


def allocate(counts):
    n = sum(counts)
    debt = [0] * len(counts)
    positions = [[] for _ in counts]
    for s in range(n):
        debt = [x+y for x, y in zip(debt, counts)]
        t = max(range(len(counts)), key=debt.__getitem__)
        debt[t] -= n
        positions[t].append(s)
        assert min(debt) > -n and sum(debt) == 0
    assert list(map(len, positions)) == counts
    return positions


def coeff(rows, period, k, j):
    return sum(e(k*angle - Q(j*(2*s+1), 2*period)) for s, angle in rows)/period


def check_columns():
    G, P = 151, 5*7
    counts = [17, 13, 121]
    old = allocate(counts)
    new = allocate([P*n for n in counts])
    # Use a unit that minimizes the finite residue majorant in §12.439.
    def charge(lam):
        return sum((k*min(k*lam % P, -k*lam % P)/P)**(-1.5)
                   for k in range(1, P))
    lam = min((v for v in range(1, P) if gcd(v, P) == 1), key=charge)
    total = 0
    largest = 0
    for label, (tau, beta) in enumerate([(Q(5, 13), Q(1, 9)), (Q(11, 12), Q(-1, 5))]):
        w = round(P*G*tau)
        src = [(s, Q(r*r+2*r+1, 37)) for r, s in enumerate(old[label])]
        slots = sorted(new[label], key=lambda s: (s-w) % (P*G))
        stretched, moved = [], []
        for r, (s, phi) in enumerate(src):
            for v in range(P):
                angle = (phi+beta+lam*v)/P
                stretched.append(((P*s+v+w) % (P*G), angle))
                moved.append((slots[P*r+v], angle))
        assert len(set(s for s, _ in moved)) == P*len(src)
        for k in (-5, -1, 1, 4):
            for j in (1, 2, 5, G//2):
                kernel = sum(e(-Q(j*(2*v+1-P), 2*P*G)) for v in range(P))/P
                predicted = coeff(src, G, k, j)*e(k*beta-Q(j*w, P*G))*kernel
                middle = coeff(stretched, P*G, P*k, j)
                assert abs(middle-predicted) < 1e-12
                error = abs(coeff(moved, P*G, P*k, j)-middle)
                # Pair in the order in which the roots were assigned.
                bound = sum(abs(e(Q(j*(s-t), P*G))-1)
                            for (s, _), (t, _) in zip(moved, stretched))/(P*G)
                assert error <= bound + 1e-12
                largest = max(largest, error)
                total += 1
        for h in range(1, P):
            assert abs(coeff(moved, P*G, h, 0)) < 1e-12
            # At nonzero j only the constant phase in each group cancels.
            for j in (1, 3):
                bound = sum(abs(e(Q(j*(s-moved[r//P*P][0]), P*G))-1)
                            for r, (s, _) in enumerate(moved))/(P*G)
                assert abs(coeff(moved, P*G, h, j)) <= bound+1e-12
    print(f'P={P}, unit={lam}, matched checks={total}, largest movement error={largest:.8f}')


def check_kernel():
    # Direct integer computation at quarter turns, with both shifts and weights.
    points = [(0, 0, 1), (1, 0, 2), (2, 1, 2), (3, 2, 1), (1, 0, 1)]
    i4 = (1, 1j, -1, -1j)

    def norm(z):
        return int(z.real)**2 + int(z.imag)**2

    def kernel(n, v):
        return norm(sum(i4[r*v % 4] for r in range(n)))

    J, W = 17, 9
    for h in range(8):
        lhs = sum((J-abs(j))*(W-abs(l)) *
                  norm(sum(c*i4[((h*j+l)*b-j*t) % 4] for b, t, c in points))
                  for j in range(1-J, J) for l in range(1-W, W))
        rhs = sum(c*d*kernel(J, h*(b-u)-t+v)*kernel(W, b-u)
                  for b, t, c in points for u, v, d in points)
        assert lhs == rhs >= (J*W)**2*sum(c*c for _, _, c in points)
    print('Two-variable Fejer identity: 8 integer slopes checked exactly')


def check_fold():
    G, M, lam = 9, 35, Q(10, 3)
    u, x = lam*Q(2, 7), Q(11, 2)/(lam*G)
    B, T = lam.denominator, (M/(lam*G)).denominator
    hits = 0
    for k in range(1, 13):
        for j in range(1, 19):
            direct = sum(e(k*(u+Q(r, B))-j*(x+Q(s, T)))
                         for r in range(B) for s in range(T))/(B*T)
            kp, jp = lam*k, j*M/(lam*G)
            ok = kp.denominator == jp.denominator == 1
            hits += ok
            expected = e(kp*Q(2, 7)-jp*Q(11, 2*M)) if ok else 0
            assert isclose(abs(direct-expected), 0, abs_tol=1e-12)
    assert hits == (12//B)*(18//T) > 0
    print(f'Rational folding: {hits} hits out of 216 pairs')


if __name__ == '__main__':
    check_columns()
    check_kernel()
    check_fold()
